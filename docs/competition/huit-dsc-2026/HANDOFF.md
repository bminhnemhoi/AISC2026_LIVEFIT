# HANDOFF cho nhóm trưởng — Vòng loại HUIT DSC 2026 (cập nhật 06/12/2026 ~21:30)

**Hạn nộp: trước 23:59 CN 06/12/2026** qua form: https://docs.google.com/forms/d/e/1FAIpQLSfaTwQKwxFBEsKh_EKdl7h-Zga4L9Mh8h1iSyAIY6FWTbuwyQ/viewform
Chấm vòng loại: **13:30 thứ Bảy 12/12/2026, Hội trường C, HUIT**. Chi tiết: `thong-bao-so-3.md`.

## Đã xong
| Hạng mục | Vị trí | Ghi chú |
|---|---|---|
| Thực nghiệm placebo "lift ảo" (MÔ PHỎNG, 200 lần lặp) | `thuc-nghiem/` | `python lift_ao_sim.py --reps 200 --dml-reps 100 --out ket-qua` (~4 phút) |
| Kết quả + bảng tổng hợp | `thuc-nghiem/ket-qua/` | xem bảng dưới |
| Hình báo cáo | `bao-cao/hinh/` | `python ve_hinh.py` trong `thuc-nghiem/` |
| Báo cáo trên **mẫu BTC**, 33 trang, đủ Phần I/II/III, 5 chương, TLTK, Phụ lục | dựng bằng `bao-cao/build_report.py` | file .docx/.pdf **không push** (có MSSV) — Hiếu gửi qua Zalo/Drive |
| Kịch bản + lời thoại video 9 cảnh | `kich-ban-video-vong-loai.md`, `video/loi-thoai.txt` | |
| Bản đồ tài nguyên từ repo LiveLift | `TAI-NGUYEN.md` | |

## Kết quả chính (MÔ PHỎNG, tác động thật = 0)
| Phương pháp | H1 ghim theo đám đông | H2 ghim theo không khí (nhiễu ẩn) |
|---|---|---|
| Dashboard | **+31,9%** (quyết định sai 91%) | **+45,7%** (sai 99,5%) |
| Chuẩn hoá người xem | +0,8% | +27,0% |
| FE pha 15 phút / Spline | +0,6% / +1,0% | +21,9% / +27,3% |
| Spline + biến trễ / DML | +0,7% / −1,7% | +5,9% / +6,9% |

Switchback khối 5 phút: báo nhầm **6,0%** [2,7; 9,3], độ lệch ≈ 0; lực 33% (+20%), 56% (+30%) với 3 phiên. Khối 10/15 phút: lực 48,5% / 42% ở +30%.

## CÒN PHẢI LÀM TRƯỚC 23:59
- [ ] **Video 3–5 phút** — đang dựng motion bằng HyperFrames. **Giọng đọc chưa có**: ElevenLabs của Hiếu hết credit (còn 10/10.000), giọng free Microsoft bị chặn 403. Cần: key ElevenLabs còn credit (giọng "Phan Hưng – Chuyên nghiệp, rõ ràng", voice_id `ApchqgVkeXBAcmEqus2C`, ~3.400 credit) **hoặc** một bạn tự đọc `video/loi-thoai.txt` (9 đoạn, ~3:40).
- [ ] Upload video YouTube (Unlisted) → dán link vào Phụ lục 2 (đang để `[DÁN LINK VIDEO ...]` trong `build_report.py`, biến `VIDEO`) → chạy lại build + `xuat_pdf.ps1`.
- [ ] Mở form nộp: form nhận .docx hay .pdf? (Thông báo 3 ghi "Word" nhưng tên file `.pdf`) → chuẩn bị cả hai, tên `HDSC2026_NgoBinhMinh_PhatHienLiftAo`.
- [ ] Đọc soát báo cáo; Phần TLTK [9] (Xie–Sharma–Mehra, POM 2025) cần điền **tên bài báo chính xác** từ DOI 10.1177/10591478251314455.
- [ ] Nộp trước 23:30, chụp màn hình xác nhận.

## Dựng lại báo cáo
```
cd bao-cao
copy thong-tin-doi.example.json thong-tin-doi.json   # điền MSSV – Họ tên (file này bị .gitignore)
python build_report.py
powershell -File xuat_pdf.ps1                         # Word cập nhật mục lục + xuất PDF
```
Lưu ý trung thực: mọi số về tác động là MÔ PHỎNG; LiveLift **chưa dự thi, chưa đạt giải** (Phụ lục 1 ghi "Chưa có"); không nhắc cuộc thi khác trong hồ sơ.
