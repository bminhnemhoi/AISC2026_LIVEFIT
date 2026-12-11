"""Thực nghiệm "lift ảo" (MÔ PHỎNG) cho đề tài HUIT DSC 2026 — đội Fprinciples.

Câu hỏi:
  Q1. Khi tác động thật của việc ghim sản phẩm bằng 0, bảng điều khiển (dashboard)
      báo "lift" bao nhiêu nếu người dẫn ghim theo thời điểm (đông người / sôi nổi)?
  Q2. Các cách hiệu chỉnh quan sát thông dụng có sửa được sai lệch đó không?
  Q3. Lịch bốc thăm theo khối (switchback) có giữ tỷ lệ báo nhầm ~5% và đủ lực không?

Mô hình sinh dữ liệu (mỗi phút t của một phiên 120 phút):
  log V_t  = log V0 + hump(t) + u_t,  u_t AR(1)       (người xem đồng thời)
  h_t      = AR(1), KHÔNG quan sát được               (độ "nóng" của phòng: lúc chốt deal, quà...)
  K_t ~ Poisson(V_t * 0.016 * exp(h_t))               (bình luận; 0.016/người xem·phút đo trên KuaiLive)
  C_t ~ Poisson(V_t * p0 * exp(h_t) * (1 + tau*pin_t))  (lượt bấm sản phẩm)

Hai kiểu người dẫn (chính sách ghim quan sát):
  H1 "theo đám đông": ghim khi người xem phút trước > 1,1 x trung vị 15 phút trước.
  H2 "theo không khí": ghim khi bình luận 3 phút gần nhất > trung bình 15 phút trước
      (bình luận phản ánh h_t, nên ghim trùng lúc phòng "nóng" — nhiễu không quan sát).
  Mỗi lần ghim giữ tối thiểu 3 phút.

Chạy:  python lift_ao_sim.py --reps 200 --out ket-qua
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from patsy import dmatrix
from sklearn.ensemble import ExtraTreesRegressor, ExtraTreesClassifier
from sklearn.model_selection import KFold

T = 120            # phút mỗi phiên (trung vị phiên shop KuaiLive: 134 phút)
N_SESS = 3         # số phiên mỗi lần lặp
V0 = 59            # người xem đồng thời nền (điểm MDE mô phỏng của LiveLift)
P0 = 0.02          # lượt bấm / người xem·phút (giả định, KuaiLive không có biến này)
COMMENT = 0.016    # bình luận / người xem·phút — đo trên KuaiLive
DECISION = 0.10    # người bán coi lift > +10% là "ghim có hiệu quả"


# ----------------------------------------------------------------------------- sinh dữ liệu
def ar1(rng, n, phi, sd):
    x = np.empty(n)
    x[0] = rng.normal(0, sd / np.sqrt(1 - phi ** 2))
    e = rng.normal(0, sd, n)
    for i in range(1, n):
        x[i] = phi * x[i - 1] + e[i]
    return x


def session_latent(rng):
    t = np.arange(T)
    hump = 0.5 * np.sin(np.pi * t / T) - 0.25          # đông dần rồi vãn
    u = ar1(rng, T, 0.9, 0.12)
    V = np.maximum(1.0, V0 * np.exp(hump + u))
    h = ar1(rng, T, 0.85, 0.22)
    K = rng.poisson(V * COMMENT * np.exp(h) * 5)          # x5: gom theo cửa sổ để quyết định ổn định hơn
    return t, V, h, K


def host_policy(kind, V, K):
    pin = np.zeros(T, dtype=int)
    hold = 0
    for i in range(T):
        if hold > 0:
            pin[i] = 1
            hold -= 1
            continue
        if i < 15:
            continue
        if kind == "H1":
            trig = V[i - 1] > 1.1 * np.median(V[i - 15:i])
        else:
            trig = K[i - 3:i].mean() > K[i - 15:i].mean() * 1.05
        if trig:
            pin[i] = 1
            hold = 2
    return pin


def switchback(rng, block):
    nb = T // block
    a = np.array([1] * (nb // 2) + [0] * (nb - nb // 2))
    rng.shuffle(a)
    return np.repeat(a, block), a


def clicks(rng, V, h, pin, tau):
    return rng.poisson(V * P0 * np.exp(h) * (1 + tau * pin))


def make_obs(rng, kind, tau):
    rows = []
    for s in range(N_SESS):
        t, V, h, K = session_latent(rng)
        pin = host_policy(kind, V, K)
        C = clicks(rng, V, h, pin, tau)
        Kobs = K / 5.0
        rows.append(pd.DataFrame(dict(sess=s, t=t, V=V, K=Kobs, pin=pin, clk=C)))
    df = pd.concat(rows, ignore_index=True)
    df["logV"] = np.log(df.V)
    for L in (1, 2, 3):
        df[f"K_l{L}"] = df.groupby("sess").K.shift(L)
        df[f"V_l{L}"] = df.groupby("sess").V.shift(L)
    return df.dropna().reset_index(drop=True)


# ----------------------------------------------------------------------------- ước lượng quan sát
def est_dashboard(d):
    return d.loc[d.pin == 1, "clk"].mean() / d.loc[d.pin == 0, "clk"].mean() - 1


def est_per_viewer(d):
    a = d.loc[d.pin == 1]
    b = d.loc[d.pin == 0]
    return (a.clk.sum() / a.V.sum()) / (b.clk.sum() / b.V.sum()) - 1


def _glm(d, X):
    m = sm.GLM(d.clk, X, family=sm.families.Poisson(), offset=d.logV).fit()
    return float(np.exp(m.params["pin"]) - 1)


def est_phase_fe(d):
    ph = (d.t // 15).astype(int).astype(str) + "_" + d.sess.astype(str)
    X = pd.get_dummies(ph, prefix="ph", drop_first=True, dtype=float)
    X.insert(0, "const", 1.0)
    X["pin"] = d.pin.astype(float)
    return _glm(d, X)


def est_spline(d):
    B = dmatrix("bs(t, df=8) + C(sess)", d, return_type="dataframe")
    B["pin"] = d.pin.astype(float)
    return _glm(d, B)


def est_spline_lags(d):
    B = dmatrix("bs(t, df=8) + C(sess) + np.log1p(K_l1) + np.log1p(K_l2) + np.log1p(K_l3) + np.log(V_l1)",
                d, return_type="dataframe")
    B["pin"] = d.pin.astype(float)
    return _glm(d, B)


def est_dml(d, seed):
    """Học máy kép (partially linear, cross-fitting 5 fold) trên tỷ lệ bấm/người xem."""
    y = (d.clk / d.V).to_numpy()
    D = d.pin.to_numpy().astype(float)
    X = d[["t", "logV", "K_l1", "K_l2", "K_l3", "V_l1", "V_l2", "V_l3"]].to_numpy()
    ry = np.zeros_like(y)
    rd = np.zeros_like(D)
    for tr, te in KFold(5, shuffle=True, random_state=seed).split(X):
        my = ExtraTreesRegressor(n_estimators=60, min_samples_leaf=8, random_state=seed, n_jobs=1).fit(X[tr], y[tr])
        md = ExtraTreesClassifier(n_estimators=60, min_samples_leaf=8, random_state=seed, n_jobs=1).fit(X[tr], D[tr])
        ry[te] = y[te] - my.predict(X[te])
        pd_ = md.predict_proba(X[te])
        rd[te] = D[te] - (pd_[:, 1] if pd_.shape[1] > 1 else 0.0)
    theta = (rd * ry).sum() / (rd * rd).sum()
    base = y[D == 0].mean()
    return float(theta / base)


METHODS = {
    "M0 Dashboard (bấm/phút)": est_dashboard,
    "M1 Chuẩn hoá theo người xem": est_per_viewer,
    "M2 Hiệu ứng cố định pha 15 phút": est_phase_fe,
    "M3 Spline thời gian": est_spline,
    "M4 Spline + biến trễ bình luận/người xem": est_spline_lags,
}


# ----------------------------------------------------------------------------- switchback
def sb_rep(rng, tau, block, burn=1, n_perm=400):
    stats_obs = []
    data = []
    for s in range(N_SESS):
        t, V, h, K = session_latent(rng)
        pin, a = switchback(rng, block)
        C = clicks(rng, V, h, pin, tau)
        keep = (t % block) >= burn
        bC = np.add.reduceat(C * keep, np.arange(0, T, block))
        bV = np.add.reduceat(V * keep, np.arange(0, T, block))
        data.append((bC, bV, a))

    def stat(assign):
        num1 = sum(bC[a_ == 1].sum() for (bC, bV, _), a_ in zip(data, assign))
        den1 = sum(bV[a_ == 1].sum() for (bC, bV, _), a_ in zip(data, assign))
        num0 = sum(bC[a_ == 0].sum() for (bC, bV, _), a_ in zip(data, assign))
        den0 = sum(bV[a_ == 0].sum() for (bC, bV, _), a_ in zip(data, assign))
        return np.log((num1 / den1) / (num0 / den0))

    obs = stat([a for (_, _, a) in data])
    perm = np.empty(n_perm)
    for k in range(n_perm):
        perm[k] = stat([rng.permutation(a) for (_, _, a) in data])
    p = (1 + np.sum(np.abs(perm) >= abs(obs))) / (n_perm + 1)
    return float(np.exp(obs) - 1), float(p)


# ----------------------------------------------------------------------------- chạy
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=200)
    ap.add_argument("--dml-reps", type=int, default=100)
    ap.add_argument("--out", default="ket-qua")
    ap.add_argument("--seed", type=int, default=20261206)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    res = {"config": dict(T=T, N_SESS=N_SESS, V0=V0, P0=P0, COMMENT=COMMENT, DECISION=DECISION,
                          reps=a.reps, dml_reps=a.dml_reps, seed=a.seed)}

    # Q1 + Q2: quan sát, tau = 0 (placebo) và tau = 0.3
    obs_rows = []
    for kind in ("H1", "H2"):
        for tau in (0.0, 0.3):
            rng = np.random.default_rng([a.seed, 1 if kind == "H1" else 2, int(tau * 10)])
            for r in range(a.reps):
                d = make_obs(rng, kind, tau)
                share = d.pin.mean()
                for name, f in METHODS.items():
                    obs_rows.append(dict(host=kind, tau=tau, rep=r, method=name, est=f(d), share=share))
                if r < a.dml_reps:
                    obs_rows.append(dict(host=kind, tau=tau, rep=r, method="M5 Học máy kép (DML)",
                                         est=est_dml(d, r), share=share))
            print(kind, tau, f"{time.time() - t0:.0f}s", flush=True)
    obs = pd.DataFrame(obs_rows)
    obs.to_csv(out / "quan-sat-tung-lan-lap.csv", index=False)

    summ = []
    for (host, tau, m), g in obs.groupby(["host", "tau", "method"]):
        e = g.est.to_numpy()
        summ.append(dict(host=host, tau=tau, method=m, n=len(e), mean_est=e.mean(),
                         bias=e.mean() - tau, sd=e.std(ddof=1), rmse=np.sqrt(np.mean((e - tau) ** 2)),
                         wrong_decision=(np.mean(e > DECISION) if tau == 0 else np.mean(e <= DECISION)),
                         pin_share=g.share.mean()))
    summ = pd.DataFrame(summ)
    summ.to_csv(out / "quan-sat-tong-hop.csv", index=False)
    res["observational"] = summ.to_dict(orient="records")

    # Q3: switchback, ablation độ dài khối
    sb_rows = []
    for block in (5, 10, 15):
        for tau in (0.0, 0.2, 0.3):
            rng = np.random.default_rng([a.seed, 9, block, int(tau * 10)])
            for r in range(a.reps):
                est, p = sb_rep(rng, tau, block)
                sb_rows.append(dict(block=block, tau=tau, rep=r, est=est, p=p))
        print("switchback", block, f"{time.time() - t0:.0f}s", flush=True)
    sb = pd.DataFrame(sb_rows)
    sb.to_csv(out / "switchback-tung-lan-lap.csv", index=False)
    ss = []
    for (block, tau), g in sb.groupby(["block", "tau"]):
        rej = np.mean(g.p < 0.05)
        ss.append(dict(block=block, tau=tau, n=len(g), mean_est=g.est.mean(), bias=g.est.mean() - tau,
                       rmse=np.sqrt(np.mean((g.est - tau) ** 2)), reject_rate=rej,
                       reject_ci_lo=max(0, rej - 1.96 * np.sqrt(rej * (1 - rej) / len(g))),
                       reject_ci_hi=min(1, rej + 1.96 * np.sqrt(rej * (1 - rej) / len(g)))))
    ss = pd.DataFrame(ss)
    ss.to_csv(out / "switchback-tong-hop.csv", index=False)
    res["switchback"] = ss.to_dict(orient="records")
    res["runtime_s"] = time.time() - t0
    (out / "tong-hop.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("done", f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
