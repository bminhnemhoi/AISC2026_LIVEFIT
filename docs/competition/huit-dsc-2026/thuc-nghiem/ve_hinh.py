"""Vẽ hình cho báo cáo từ ket-qua/*.csv (chạy sau lift_ao_sim.py).  python ve_hinh.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch

import lift_ao_sim as S

OUT = Path("../bao-cao/hinh"); OUT.mkdir(parents=True, exist_ok=True)
R = Path("ket-qua")
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 12, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 100, "savefig.dpi": 220, "savefig.bbox": "tight"})
CORAL, TEAL, GREY, NAVY = "#E4572E", "#17A398", "#9AA5B1", "#1B2A41"

obs = pd.read_csv(R / "quan-sat-tong-hop.csv")
sb = pd.read_csv(R / "switchback-tong-hop.csv")
short = {m: m.split(" ", 1)[0] for m in obs.method.unique()}
label = {"M0": "Dashboard", "M1": "Chuẩn hoá\nngười xem", "M2": "FE pha\n15 phút", "M3": "Spline\nthời gian",
         "M4": "Spline +\nbiến trễ", "M5": "Học máy\nkép (DML)"}

# --- Hình: một phiên minh hoạ (H2) ------------------------------------------------------------
rng = np.random.default_rng(7)
t, V, h, K = S.session_latent(rng)
pin = S.host_policy("H2", V, K)
C = S.clicks(rng, V, h, pin, 0.0)
fig, ax = plt.subplots(3, 1, figsize=(10, 6.2), sharex=True, gridspec_kw={"height_ratios": [1.2, 1, 1]})
for a in ax:
    for i in range(len(t)):
        if pin[i]:
            a.axvspan(t[i] - .5, t[i] + .5, color=CORAL, alpha=.13, lw=0)
ax[0].plot(t, V, color=NAVY); ax[0].set_ylabel("Người xem\nđồng thời")
ax[1].plot(t, np.exp(h), color=GREY, ls="--", label="độ \"nóng\" của phòng (ẩn)"); ax[1].set_ylabel("Hệ số ẩn")
ax[1].legend(loc="upper right", frameon=False, fontsize=10)
ax[2].bar(t, C, color=NAVY, width=.9); ax[2].set_ylabel("Lượt bấm\n/phút"); ax[2].set_xlabel("Phút trong phiên")
ax[0].set_title("Vùng tô đỏ = phút đang ghim (người dẫn kiểu H2). Tác động thật của ghim = 0", fontsize=12)
fig.savefig(OUT / "h-phien-minh-hoa.png"); plt.close(fig)

# --- Hình: lift ảo theo phương pháp (tau = 0) -------------------------------------------------
d0 = obs[obs.tau == 0].copy(); d0["m"] = d0.method.map(short)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
for ax, host, ttl in zip(axs, ["H1", "H2"], ["H1 – ghim theo đám đông", "H2 – ghim theo không khí bình luận"]):
    g = d0[d0.host == host].sort_values("m")
    cols = [CORAL if m == "M0" else (TEAL if abs(b) < .1 else "#F2A541") for m, b in zip(g.m, g.mean_est)]
    ax.bar(range(len(g)), g.mean_est * 100, yerr=g.sd * 100, color=cols, capsize=4, error_kw={"lw": 1, "color": "#555"})
    for i, v in enumerate(g.mean_est * 100):
        ax.text(i, v + (3 if v >= 0 else -6), f"{v:+.1f}%", ha="center", fontsize=10, fontweight="bold")
    ax.axhline(0, color="k", lw=1); ax.axhline(10, color=CORAL, lw=1, ls=":")
    ax.text(len(g) - .5, 11, "ngưỡng quyết định +10%", ha="right", color=CORAL, fontsize=9)
    ax.set_xticks(range(len(g))); ax.set_xticklabels([label[m] for m in g.m], fontsize=9.5)
    ax.set_title(ttl, fontsize=12)
axs[0].set_ylabel("Lift ước lượng khi tác động thật = 0 (%)")
fig.savefig(OUT / "h-lift-ao.png"); plt.close(fig)

# --- Hình: tỷ lệ quyết định sai -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 3.8))
w = .38
for k, (host, col) in enumerate([("H1", NAVY), ("H2", CORAL)]):
    g = d0[d0.host == host].sort_values("m")
    ax.bar(np.arange(len(g)) + (k - .5) * w, g.wrong_decision * 100, w, color=col, label=host)
    for i, v in enumerate(g.wrong_decision * 100):
        ax.text(i + (k - .5) * w, v + 1.5, f"{v:.0f}", ha="center", fontsize=9)
ax.set_xticks(range(6)); ax.set_xticklabels([label[m] for m in sorted(label)], fontsize=9.5)
ax.set_ylabel("% lần lặp báo lift > +10%"); ax.legend(frameon=False); ax.set_ylim(0, 108)
fig.savefig(OUT / "h-quyet-dinh-sai.png"); plt.close(fig)

# --- Hình: switchback ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4))
for b, col in [(5, TEAL), (10, NAVY), (15, GREY)]:
    g = sb[sb.block == b].sort_values("tau")
    ax.errorbar(g.tau * 100, g.reject_rate * 100, yerr=[(g.reject_rate - g.reject_ci_lo) * 100, (g.reject_ci_hi - g.reject_rate) * 100],
                marker="o", color=col, capsize=4, label=f"khối {b} phút")
ax.axhline(5, color=CORAL, ls=":", lw=1); ax.text(1, 7, "mức danh nghĩa 5%", color=CORAL, fontsize=9)
ax.set_xlabel("Tác động thật của việc ghim (%)"); ax.set_ylabel("Tỷ lệ bác bỏ H0 (%)")
ax.set_xticks([0, 20, 30]); ax.legend(frameon=False)
fig.savefig(OUT / "h-switchback.png"); plt.close(fig)

# --- Hình: KuaiLive (số từ docs/benchmarks/kuailive-calibration.md) ---------------------------
q = ["p25", "trung vị", "trung bình", "p75", "p90"]
stay = [0.03, 0.09, 2.04, 0.57, 3.41]; eng = [1.8, 3.6, 10.0, 10.4, 29.1]; sess = [85, 134, 166, 202, 290]
fig, axs = plt.subplots(1, 2, figsize=(11, 3.8))
x = np.arange(5)
axs[0].bar(x - .2, stay, .4, color=GREY, label="mọi lượt vào phòng"); axs[0].bar(x + .2, eng, .4, color=TEAL, label="người xem gắn bó (> 1 phút)")
axs[0].set_yscale("log"); axs[0].set_xticks(x); axs[0].set_xticklabels(q); axs[0].set_ylabel("Thời gian ở lại (phút, thang log)")
axs[0].legend(frameon=False, fontsize=9)
axs[1].bar(x, sess, color=NAVY); axs[1].set_xticks(x); axs[1].set_xticklabels(q); axs[1].set_ylabel("Thời lượng phiên shop (phút)")
for i, v in enumerate(sess):
    axs[1].text(i, v + 4, str(v), ha="center", fontsize=9)
fig.savefig(OUT / "h-kuailive.png"); plt.close(fig)

# --- Hình: quy trình ----------------------------------------------------------------------------
steps = [("Dữ liệu KuaiLive\n(1,16 triệu phòng shop)", NAVY), ("Hiệu chỉnh\nmô phỏng", NAVY), ("Placebo:\ntác động thật = 0", CORAL),
         ("2 kiểu người dẫn\nH1 · H2", CORAL), ("6 cách đo\nquan sát", "#F2A541"), ("Lịch bốc thăm\nkhối 5/10/15 phút", TEAL),
         ("Độ lệch · RMSE\nbáo nhầm · lực", TEAL), ("Kết luận cho\nngười bán", NAVY)]
fig, ax = plt.subplots(figsize=(12, 2.6)); ax.axis("off"); ax.set_xlim(0, len(steps) * 1.5); ax.set_ylim(0, 1.6)
for i, (s, c) in enumerate(steps):
    ax.add_patch(FancyBboxPatch((i * 1.5 + .05, .35), 1.25, .9, boxstyle="round,pad=0.03", fc=c, ec="none", alpha=.92))
    ax.text(i * 1.5 + .675, .8, s, ha="center", va="center", color="white", fontsize=9.5, fontweight="bold")
    if i < len(steps) - 1:
        ax.annotate("", xy=(i * 1.5 + 1.52, .8), xytext=(i * 1.5 + 1.32, .8), arrowprops=dict(arrowstyle="->", lw=1.4))
fig.savefig(OUT / "h-quy-trinh.png"); plt.close(fig)
print("ok", sorted(p.name for p in OUT.glob("h-*.png")))
