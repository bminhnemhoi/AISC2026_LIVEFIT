# Tài nguyên cho bài HUIT Data Science Challenge 2026 — đội Fprinciples

Clone ngày 06/12/2026 từ `github.com/bminhnemhoi/AISC2026_LIVEFIT` (repo dự án LiveLift của nhóm, đủ 8 nhánh).
Đề tài HUIT: *Phát hiện "lift ảo" trên bảng điều khiển livestream bán hàng*, phát triển từ LiveLift.

> **Tư cách của LiveLift (xác nhận 06/12/2026):** dự án nhóm tự xây dựng, **chưa đem đi dự thi, chưa đạt giải**.
> Các thư mục trong repo có tên cuộc thi khác (`docs/competition/sang-tao-tre-2026/`, `AISC26-*`, `thuyet-minh/`…) chỉ là **bản nháp nội bộ**.
> Chỉ lấy số liệu/phương pháp từ đó. **Không đưa tên cuộc thi nào khác vào báo cáo HUIT.**

## Cấu trúc thư mục

| Thư mục | Nội dung |
|---|---|
| `AISC2026_LIVEFIT/` | nhánh `main`: lõi Python `src/livelift/`, dashboard Next.js `next/`, tài liệu `docs/` |
| `nhanh/agent_codex_friend-full-project/` | bản đầy đủ nhất của sản phẩm: `next/src`, `docs/brand`, `docs/validation`, `docs/livedesk` |
| `nhanh/handoff_livelift-current-19a7dbd/` | bản sản phẩm bàn giao 08/10, `docs/validation`, `next/acceptance` |
| `nhanh/vong2_giao-dien-1910/` | giao diện 2.0, tài khoản 3 vai, trang tổng quan |
| `nhanh/tien_aisc-round2/` | script kiểm tra demo |
| `nhanh/hieu_huit-dsc-2026-boi-canh/` | bộ ngữ cảnh HUIT DSC (PR #8) |

Làm việc trên từng nhánh: `git -C AISC2026_LIVEFIT worktree list`.

## Lấy gì cho chương nào của báo cáo

| Phần báo cáo HUIT | Tài nguyên (đường dẫn trong `AISC2026_LIVEFIT/`) |
|---|---|
| **I.3 Tổng quan tài liệu** | `docs/research/2026-08-24-switchback-design.md`, `2026-08-24-estimators.md`, `2026-08-24-datasets-simulation.md`, `2026-10-15-tong-quan-nghien-cuu-va-thi-truong.md`, `2026-09-17-thi-truong-trung-quoc-an-do-va-bai-bao-moi.md` |
| **Cơ sở lý thuyết** | `docs/research/2026-08-24-estimators.md`, `PREREGISTRATION.md` (giả thuyết, khối 5 phút, kiểm định ngẫu nhiên hoá), `src/livelift/analysis/estimators.py`, `adjust.py`, `carryover.py`, `power.py` |
| **Dữ liệu** | `docs/benchmarks/kuailive-calibration.md` (KuaiLive: 1,16 triệu phòng shop, phân phối ở lại, tốc độ bình luận), `analysis/calibration/kuailive_calibration.py`, `docs/benchmarks/live-fire-da-nguon.md` (19.126 bình luận VOD công khai) |
| **Phương pháp + thực nghiệm** | `src/livelift/sim/` (LiveRoomSim, lưới kiểm định), `docs/benchmarks/liveroom-kiem-dinh.md`, `sim-validation-report.md`, `order-mde.md`, `docs/benchmarks/data/liveroom-grid/` |
| **Bộ số đã kiểm chứng** | `docs/competition/FACT-SHEET.md` mục 2 — **chỉ trích số có ghi lệnh sinh lại**; bỏ các dòng đánh dấu "KHÔNG DÙNG" / "không tái lập được" |
| **Sản phẩm** | `next/` (dashboard), `docs/HUONG-DAN-SU-DUNG.md`, `docs/kien-truc/`, `docs/img/`, `DESIGN.md` |
| **Hạn chế (viết trung thực)** | FACT-SHEET: **0 phiên thí nghiệm thật**; số người xem 5–15 là ước tính; nhãn ý định do tác tử AI gán, chưa có nhãn người |

## Chưa có trong repo
- **Dữ liệu thô KuaiLive / KuaiLive-M3 / Douyin**: bị `.gitignore`, phải tải lại từ nguồn gốc (`data/raw/kuailive/KuaiLive/room.csv`…).
- **`docs/CAP-NHAT-12-2026.md`** và kết quả placebo (+21,5%, −14,5…+10,5%) mà Minh nêu ở issue #9: chỉ có trên máy Minh, **chưa push**.
