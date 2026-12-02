# Rubric chấm điểm — HUIT Data Science Challenge 2026

## 0. Tình trạng nguồn (kiểm tra ngày 02/12/2026)

- **Phiếu chấm chi tiết chưa được công bố.** Trang thông báo của Khoa CNTT và trang Tuyển sinh chỉ có 3 file đính kèm: Thể lệ PDF, Mẫu phiếu đăng ký, Mẫu báo cáo. Tìm trên web cũng không thấy phiếu chấm hay rubric con nào của HUIT DSC. Các kết quả tìm được đều thuộc UIT DSC (cuộc thi khác).
- Nguồn **chính thức duy nhất** là **Thể lệ Điều 7**: 6 tiêu chí kèm trọng số cho 2 vòng (mục 1 bên dưới).
- **Mục 2 là bản chi tiết do đội tự suy ra** từ Thể lệ Điều 4.2, 4.3, 5.3, 7.3, 8 và các yêu cầu trong Mẫu báo cáo. Bản này dùng để tự chấm và rà soát, **không phải phiếu chấm của BTC**.
- Nếu cần phiếu chấm chính thức, email đầu mối chuyên môn **TS. Trần Thị Thanh Dịu — diuttt@huit.edu.vn**. Thể lệ Điều 6.1 nói BGK chấm "theo phiếu chấm tại Điều 7", nên có thể BTC không phát hành thêm phiếu nào khác.

## 1. Rubric chính thức (Thể lệ Điều 7)

| TT | Tiêu chí | Sơ khảo | Chung kết |
|---|---|---|---|
| 1 | Bài toán rõ ràng, có ý nghĩa thực tiễn | 15 | 10 |
| 2 | Dữ liệu: nguồn gốc, chất lượng, tiền xử lý và phân tích khám phá | 20 | 15 |
| 3 | Phương pháp và thiết kế thực nghiệm đúng đắn, phù hợp bài toán | 25 | 20 |
| 4 | Kết quả phân tích, mô hình và khả năng diễn giải | 20 | 20 |
| 5 | Tính ứng dụng, sáng tạo và khả năng phát triển | 10 | 15 |
| 6 | Chất lượng báo cáo, video, poster, trình bày và trả lời câu hỏi | 10 | 20 |
| | **Tổng** | **100** | **100** |

**Nguyên tắc chấm (Điều 7, 9):**
- Mỗi thành viên BGK chấm **độc lập**, thang 100. Điểm đội là **trung bình cộng** điểm của các thành viên BGK.
- Chỉ số mô hình được đánh giá **trong tương quan với bài toán và dữ liệu**. BGK không so độ chính xác giữa các đề tài khác loại.
- Đồng điểm thì xét lần lượt **TC3 → TC4 → TC2**, cuối cùng do Trưởng BGK quyết định.
- **Điểm chung kết là kết quả chung cuộc.** Điểm sơ khảo chỉ dùng để lọc **tối đa 15 đội, mỗi đội ≥ 50/100**.
- Thành viên BGK hướng dẫn trực tiếp một đội thì không chấm đội đó. Điểm của đội được lấy trung bình trên các thành viên còn lại.
- **BGK sơ khảo:** 5 giảng viên trong trường. **BGK chung kết:** 2 giảng viên trong trường và **3 chuyên gia ngoài trường**.

**Trọng số dịch chuyển giữa hai vòng:**
- Sơ khảo nặng về kỹ thuật: TC2 + TC3 + TC4 = **65/100**.
- Chung kết giảm TC1–TC3 và tăng **TC5 (+5)** và **TC6 (+10)**: tính ứng dụng và chất lượng trình bày/Q&A chiếm **35/100**. Vì có 3 chuyên gia ngoài trường, chung kết cần nhấn mạnh giá trị thực tế và demo.
- **TC3 có trọng số lớn nhất ở cả hai vòng và là tiêu chí phá hòa đầu tiên**, nên cần đầu tư nhiều nhất.

## 2. Rubric chi tiết để tự chấm (đội tự suy ra, không chính thức)

Cách dùng: mỗi tiêu chí con chấm **0 / 0,5 / 1** (thiếu / có nhưng yếu / đạt). Điểm tiêu chí = (tổng điểm con ÷ số tiêu chí con) × trọng số. Nên tự chấm trước 06/12 và trước 10/01.

### TC1 — Bài toán rõ ràng, có ý nghĩa thực tiễn (15 / 10)
- [ ] Phát biểu bài toán trong 1–2 câu, có đầu vào và đầu ra rõ ràng.
- [ ] Nêu **đối tượng sử dụng kết quả** (ai dùng) và **quyết định** mà kết quả hỗ trợ (Điều 4.2, 4.3).
- [ ] Có số liệu hoặc bằng chứng cho thấy vấn đề có thật (quy mô, chi phí, tần suất).
- [ ] Mục tiêu cụ thể **đo được** (Mẫu báo cáo mục I.4.2).
- [ ] Phạm vi rõ ràng, nói rõ những gì **không** làm (Mẫu báo cáo mục I.5.2).
- [ ] Thuộc ít nhất một dạng bài: phân tích, dự báo, phân loại, phát hiện quy luật, hỗ trợ ra quyết định (Điều 4.1).

### TC2 — Dữ liệu (20 / 15)
- [ ] **Nguồn gốc rõ ràng**: tên nguồn, link, thời điểm thu thập, **giấy phép/quyền sử dụng** (Điều 8.2).
- [ ] Không công bố dữ liệu cá nhân hoặc nội bộ chưa được phép; có ẩn danh hóa nếu cần.
- [ ] Mô tả dữ liệu: số dòng, số cột, khoảng thời gian, từ điển biến.
- [ ] Đánh giá chất lượng: missing, trùng lặp, ngoại lai, nhiễu nhãn, mất cân bằng, **leakage**.
- [ ] Tiền xử lý có lý do cho từng bước và **tái lập được** (script hoặc notebook).
- [ ] EDA **có insight** gắn với bài toán và dẫn tới lựa chọn feature hoặc mô hình, không chỉ vẽ phân phối.
- [ ] Bàn về tính đại diện: dữ liệu có phản ánh đúng đối tượng sử dụng không, có thiên lệch gì.
- [ ] Có dữ liệu mẫu cho BGK truy cập (Điều 5.3).

### TC3 — Phương pháp và thiết kế thực nghiệm (25 / 20) — tiêu chí phá hòa đầu tiên
- [ ] Lý do chọn phương pháp gắn với đặc điểm bài toán và dữ liệu.
- [ ] Có **tổng quan tài liệu**: so sánh với công trình liên quan, chỉ ra khoảng trống (Mẫu báo cáo mục I.3).
- [ ] Có **baseline/đối chứng**: mô hình đơn giản, heuristic hoặc cách làm hiện tại.
- [ ] Chia dữ liệu đúng: train/val/test, **chia theo thời gian nếu là dự báo**, chia theo nhóm nếu có nguy cơ rò rỉ.
- [ ] Metric **phù hợp bài toán và chi phí sai lầm**, không chỉ dùng accuracy. Giải thích lý do chọn metric.
- [ ] Tuning có kiểm soát (CV, không tune trên tập test); cố định seed.
- [ ] **Ablation** hoặc thí nghiệm so sánh để chứng minh từng thành phần có đóng góp.
- [ ] Kiểm tra overfitting và độ ổn định (nhiều fold hoặc seed, khoảng tin cậy).
- [ ] Mô tả rõ phần đội tự làm với thư viện/mô hình tiền huấn luyện/AI bên ngoài (Điều 8.1).

### TC4 — Kết quả và khả năng diễn giải (20 / 20)
- [ ] Bảng kết quả đầy đủ: baseline so với các mô hình, nhiều metric, có độ lệch chuẩn hoặc khoảng tin cậy.
- [ ] Kết quả được đặt **trong tương quan với bài toán**, ví dụ "giảm X% chi phí" thay vì chỉ "F1 = 0,87" (Điều 7.3).
- [ ] Diễn giải mô hình: feature importance, SHAP hoặc PDP, ví dụ cụ thể.
- [ ] **Phân tích lỗi**: các trường hợp chưa đạt và lý do (Mẫu báo cáo yêu cầu).
- [ ] Chuyển kết quả thành **thông tin hoặc đề xuất hành động** cho người dùng (Điều 4.3).
- [ ] Kết quả **trung thực, chạy lại được**: có source, log thực nghiệm, file gốc (Điều 8.3).

### TC5 — Ứng dụng, sáng tạo, khả năng phát triển (10 / 15)
- [ ] Có sản phẩm thể hiện mạch **dữ liệu → mô hình → hỗ trợ quyết định**: dashboard, web app, desktop app hoặc bản demo (Điều 4.3).
- [ ] Điểm mới hoặc khác biệt so với cách làm hiện có. Nếu phát triển từ đồ án cũ thì **nêu rõ đóng góp mới** (Điều 4.4).
- [ ] Có kịch bản triển khai thực tế: ai vận hành, dữ liệu cập nhật thế nào, chi phí.
- [ ] Hướng phát triển cụ thể, xuất phát từ hạn chế thực tế.
- [ ] Chỉ mô tả tính năng **đã triển khai**, tách riêng tính năng dự kiến.

### TC6 — Chất lượng báo cáo, video, poster, trình bày, Q&A (10 / 20)
**Sơ khảo (báo cáo và video):**
- [ ] Báo cáo **đúng mẫu BTC**, định dạng PDF, đã xóa hết chữ hướng dẫn, mục lục và danh mục tự động (xem `mau-bao-cao.md`).
- [ ] Video **≤ 5 phút** có đủ: bài toán, dữ liệu, phương pháp, kết quả chính, demo.
- [ ] Link mã nguồn và dữ liệu **mở được bằng tab ẩn danh**.
- [ ] Hình và bảng đánh số, có caption, được nhắc tới trong văn bản; trích dẫn đầy đủ.

**Chung kết (poster, slide, thuyết trình):**
- [ ] Poster A0 dọc đọc được từ xa 2 m, có luồng rõ ràng và QR dẫn tới demo hoặc code.
- [ ] Trình bày **đúng 6 phút**, có demo trực tiếp và video dự phòng.
- [ ] Q&A 4 phút: mọi thành viên nắm được toàn bộ pipeline, có phân vai trả lời.

## 3. Quy tắc loại hoặc trừ điểm (không nằm trong 100 điểm nhưng có thể làm mất hồ sơ)

| Tình huống | Hậu quả | Nguồn |
|---|---|---|
| Nộp trễ, thiếu thành phần bắt buộc, link không truy cập được | **Không được chấm** | Điều 5.4 |
| Đề tài đã đạt giải ở cuộc thi khác | Không hợp lệ | Điều 4.4 |
| Không khai báo đề tài phát triển từ đồ án cũ | Vi phạm | Điều 4.4 |
| Trình bày sản phẩm bên thứ ba như tự làm, không khai báo AI/thư viện/mô hình đáng kể | Nhắc nhở → trừ điểm → không công nhận → hủy kết quả → thu hồi giải | Điều 8.1, 8.4 |
| Dữ liệu sai giấy phép, công bố dữ liệu cá nhân hoặc nội bộ | Như trên | Điều 8.2, 8.4 |
| Kết quả không trung thực, không chạy lại được khi BGK yêu cầu | Như trên | Điều 8.3, 8.4 |
| Sơ khảo dưới 50/100 | Không vào chung kết | Điều 6.1 |

## 4. Tham khảo: các nguồn đã tìm nhưng **không dùng**
- UIT Data Science Challenge (ĐH CNTT, ĐHQG-HCM): thi theo bảng xếp hạng, chấm bằng metric tự động (Recall@5, METEOR…). Khác hoàn toàn với HUIT DSC.
- VinUni DS Contest: guideline của trường khác, không áp dụng.
