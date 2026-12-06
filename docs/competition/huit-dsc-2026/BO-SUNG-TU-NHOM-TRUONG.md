# Bổ sung từ nhóm trưởng cho hồ sơ vòng loại HUIT DSC 2026 (06/12/2026, 21:45)

Gửi Hiếu. Trang này trả lời các mục đang chặn trong `HANDOFF.md` và đưa thêm **bằng chứng trên dữ liệu thật** mà báo cáo hiện chưa có. Báo cáo hiện chỉ có phần MÔ PHỎNG.

Toàn bộ kết quả nghiên cứu, kèm nhãn và nguồn, nằm ở [`docs/CAP-NHAT-12-2026.md`](../../CAP-NHAT-12-2026.md). Chỉ dùng số trong bảng ở mục 8 của tệp đó, giữ nguyên nhãn.

## 1. Trả lời các mục trong HANDOFF

- **TLTK [9]:** Xie, S., Sharma, S., Mehra, A. (2025). *Designing E-commerce Livestreams: How Product Presentation Duration Affects Sales?* Production and Operations Management, 34(12), 4079–4096. DOI 10.1177/10591478251314455.
- ⚠️ **Phụ lục 1 và câu "LiveLift chưa dự thi" phải sửa.** LiveLift **đã dự thi** AISC'26 (vòng 2 thi ngày 22/10/2026 tại UIT) và đã tham gia Sáng tạo trẻ AI 2026. Thể lệ Điều 4.4 chỉ cấm đề tài **đã đạt giải**, không cấm đề tài đã dự thi. Ghi "chưa dự thi" là khai sai, có thể bị hủy kết quả theo Điều 8.4. Viết đúng như sau:
  > "Đề tài phát triển từ dự án LiveLift của nhóm, đã tham gia AISC'26 và Sáng tạo trẻ AI 2026, chưa đạt giải."

  Trạng thái giải thưởng do Minh xác nhận lần cuối trước khi nộp.
- **Định dạng nộp:** chuẩn bị cả `.docx` và `.pdf`, đặt tên `HDSC2026_NgoBinhMinh_PhatHienLiftAo`.
- **Giọng đọc video:** nhóm không có key ElevenLabs. Cách nhanh nhất là một bạn tự đọc `video/loi-thoai.txt` bằng điện thoại, khoảng 3:40, rồi ghép vào motion. Giọng người thật cũng tốt hơn khi bị chấm ở tiêu chí 6.

## 2. Thêm vào báo cáo: "Kiểm chứng trên dữ liệu thật công khai"

Đây là phần nâng điểm TC2 (dữ liệu) và TC4 (kết quả) mạnh nhất. Nên thêm một mục ngắn (1–1,5 trang) vào chương Thực nghiệm, **sau** phần mô phỏng. Có thể dán nguyên văn đoạn dưới.

> **Kiểm chứng trên dữ liệu thật (phép thử giả dược).** Dữ liệu công khai không có sự kiện ghim, nên nhóm đặt các lần ghim giả lập **không có tác động** lên chuỗi số liệu thật. Mọi mức tăng mà bảng điều khiển báo ra vì thế đều là "lift ảo".
>
> - Trên 9.641 lượt giới thiệu sản phẩm (418 phiên) của Douyin, nếu người dẫn ghim lúc phòng đông, bảng điều khiển báo **+56,9%** (KTC 95% 37,3–77,0%).
> - Trên 1.453 phòng KuaiLive, người xem mỗi phòng được chia ngẫu nhiên thành hai nửa: nửa A quyết định lúc ghim, nửa B dùng để đo. Người dẫn ghim theo lượng người xem cho mức tăng **+21,5% mỗi người xem** (KTC 95% 17,0–26,1%).
> - Sáu cách hiệu chỉnh theo thời gian cho kết quả từ **−14,5% đến +10,5%** trên cùng dữ liệu không có tác động. Không cách nào sửa đúng cho cả hai kiểu người dẫn.
> - Lịch bốc thăm khối 5 phút trên cùng dữ liệu báo nhầm **4,6%** (Douyin: 5,1%). Khi cấy tác động +30%, ước lượng là **30,3%** và khoảng tin cậy phủ đúng **95,4%** số lần (Douyin: 30,5%; 95,2%).
>
> (Nhãn: QUAN SÁT · ghim giả lập. Phép hiệu chỉnh được chạy sau khi đã xem dữ liệu.)

Thêm câu giới hạn này ngay sau đoạn trên:

> "Dữ liệu KuaiLive mỏng (vài người xem được lấy mẫu mỗi phòng), nên lực phát hiện ở thí nghiệm 3 phòng chỉ khoảng 4%. Phép thử này kiểm tra tính đúng của phương pháp, chưa đo được tác động thật của việc ghim."

Nguồn dữ liệu cho mục Dữ liệu và TLTK:
- **KuaiLive:** Qu và cs., SIGIR 2026.
- **KuaiLive-M3:** Guo và cs., arXiv 2607.24862, Hugging Face `imgkkk2004/KuaiLive-M3`. Xử lý theo giấy phép CC BY-NC-SA 4.0.
- **Douyin product-pitch:** Yang, Zhao & Li, JRCS 84 (2025) 104211. Mendeley DOI 10.17632/7jvnfjg6y7.1. CC BY-NC 3.0.

## 3. Điểm mạnh nên nhấn trong báo cáo và video (TC3, TC5)

1. **Đối chứng với 5 thiết kế đã công bố** (Bojinov và cs.; Hu & Wager; Liu & Zhong; Xiong và cs.; Ni và cs.), chạy trên 30.000 lần lặp (MÔ PHỎNG).
   - Khi mọi thiết kế dùng chung một cách phân tích, chúng gần nhau. **Phần lớn khác biệt nằm ở cách phân tích**, mà cách phân tích (kiểm định ngẫu nhiên hoá) là phần LiveLift làm.
   - Viết đúng như vậy, **không** viết "thiết kế của LiveLift tốt nhất".
2. **Sản phẩm chạy thật:** bàn thí nghiệm, niêm phong lịch (SHA-256), phòng xem, kết luận ĐỔI / GIỮ / ĐO THÊM. Ảnh giao diện đã có trong `bao-cao/hinh/`.
3. **Trung thực:** 0 phiên với người bán thật. Bước tiếp theo là 6–12 phiên có lịch niêm phong. Ghi vào mục Hướng phát triển.

## 4. Không nên đưa vào hồ sơ

- Phần "khán giả là tác tử AI" (E15) và "máy phân biệt bình luận thật/AI" (E17). Hai phần này phức tạp và dễ bị hỏi vặn trong 5 phút. Nếu cần một câu, đưa vào Hướng phát triển.
- Tên hội nghị hoặc tên bài báo của nghiên cứu nền tảng.
