# HUIT Data Science Challenge 2026 — bộ ngữ cảnh cuộc thi

Thư mục này gom toàn bộ thông tin chính thức về **HUIT Data Science Challenge 2026** (Khoa CNTT, ĐH Công Thương TP.HCM). Đội mình thi với tư cách **đội khách mời ĐH Tôn Đức Thắng** (Thể lệ Điều 3.2). Dữ liệu được rà soát và đối chiếu với thể lệ gốc ngày 02/12/2026.

## Mốc thời gian

| Mốc | Hạn |
|---|---|
| Đăng ký (form Google) | hết **23:59 thứ Tư 02/12/2026** |
| **Nộp hồ sơ sơ khảo**: báo cáo theo mẫu + video **3–5 phút** (link video trong Phụ lục) — xem `thong-bao-so-3.md` | **23:59 CN 06/12/2026** |
| Vòng sơ khảo (chấm hồ sơ, đội có mặt trả lời BGK) | **13:30 thứ Bảy 12/12/2026, Hội trường C** (Thông báo số 3) |
| Công bố vào chung kết (tối đa 15 đội, ≥ 50/100) | muộn nhất 15/12/2026 |
| Nộp poster A0 dọc + slide | 23:59 CN 10/01/2027 |
| Vòng chung kết (6 phút trình bày + 4 phút Q&A) | 13:00 CN 17/01/2027 |

## Đọc theo thứ tự

1. [`HUIT_DSC2026_thong-tin.md`](HUIT_DSC2026_thong-tin.md): tổng hợp thể lệ, các vòng thi, giải thưởng, lưu ý cho đội khách mời, checklist theo mốc.
2. [`rubric-cham-diem.md`](rubric-cham-diem.md): rubric chính thức (Điều 7) và rubric chi tiết để tự chấm. **BTC không công bố phiếu chấm chi tiết.**
3. [`mau-bao-cao.md`](mau-bao-cao.md): cấu trúc và định dạng mẫu báo cáo bắt buộc.
4. [`phieu-dang-ky.md`](phieu-dang-ky.md): hướng dẫn điền phiếu đăng ký.
5. [`metadata.txt`](metadata.txt): link nguồn, mốc thời gian, các ô thông tin đội/đề tài/trạng thái nộp cần điền.

File gốc của BTC (không sửa):
- `khdl-the-le-huit-data-science-challenge-2026.pdf`: thể lệ
- `mau_bao_cao_huit_data_2026-20261202141926-2d54.docx`: mẫu báo cáo (viết trực tiếp vào file này rồi xuất PDF)
- `mau_dang_ky_huit_data_science_challenge_2026_it.docx`: mẫu phiếu đăng ký

## Điểm khác biệt chính so với các cuộc thi đội đã làm

- **Không có dataset hay leaderboard.** Đội tự chọn một bài toán Khoa học dữ liệu có ý nghĩa thực tiễn. Sản phẩm phải đi trọn mạch **dữ liệu → mô hình/phân tích → thông tin hỗ trợ ra quyết định** cho một người dùng cụ thể.
- Ở sơ khảo, **phương pháp và thiết kế thực nghiệm (25đ)** cộng **dữ liệu (20đ)** cộng **kết quả và diễn giải (20đ)** chiếm 65/100. Phương pháp là tiêu chí phá hòa đầu tiên.
- Chung kết có **3 chuyên gia ngoài trường**. Tính ứng dụng và phần trình bày chiếm 35/100.
- Đề tài **chưa được đạt giải ở cuộc thi khác**. Nếu phát triển từ dự án cũ (ví dụ LiveLift) thì phải khai báo và nêu đóng góp mới (Điều 4.4).

## Việc tiếp theo: research ý tưởng (giao nhóm trưởng)

Từ đăng ký đến hạn nộp hồ sơ chỉ còn khoảng 4 ngày, nên cần chốt đề tài sớm. Đầu ra mong muốn là **2–3 ý tưởng**, mỗi ý tưởng trả lời được:

1. **Bài toán và người dùng:** ai ra quyết định gì, hiện đang dựa vào cảm tính ra sao?
2. **Dữ liệu:** nguồn cụ thể, link, giấy phép, quy mô. Lấy được ngay trong 1 ngày không? Có dữ liệu cá nhân không?
3. **Phương pháp:** baseline → mô hình chính → metric gắn với chi phí sai lầm. Có ablation hay đối chứng gì?
4. **Sản phẩm:** dashboard hoặc app gì minh họa việc hỗ trợ ra quyết định?
5. **Rủi ro:** làm kịp trước 06/12 không? Có trùng đề tài đã đạt giải không?
6. **Tự chấm nhanh** theo `rubric-cham-diem.md` mục 2.

Chấm từng ý tưởng theo [rubric](rubric-cham-diem.md), rồi chốt một đề tài và điền vào `metadata.txt` mục `[de_tai]`.
