# LiveLift: cập nhật tình trạng dự án (02/12/2026)

*Đội AISC26-0039, TDTU, track Data Driven Business, AISC'26. Tài liệu này gom trạng thái sản phẩm, tiến độ cuộc thi và bằng chứng nghiên cứu tính đến 02/12/2026, để người viết hồ sơ dự thi có một chỗ tra cứu. Mọi con số mang nhãn nguồn. Số sản phẩm và số cuộc thi lấy từ [`canon/so.yaml`](canon/so.yaml) và [`competition/FACT-SHEET.md`](competition/FACT-SHEET.md); số nghiên cứu lấy từ báo cáo thí nghiệm của nghiên cứu nền tảng (kho riêng, không công khai).*

**Nhãn dùng trong tài liệu**

| Nhãn | Nghĩa |
|---|---|
| THẬT | đo trên dữ liệu hoặc sự kiện có thật, chạy lại được |
| MÔ PHỎNG | sinh từ bộ mô phỏng, biết trước đáp án |
| QUAN SÁT | dữ liệu công khai có thật, không có bốc thăm hay can thiệp. Ở mục 5, "QUAN SÁT · ghim giả lập" nghĩa là lần ghim do máy đặt lên dữ liệu thật và không có tác động thật, nên con số đo sai số của phương pháp chứ không đo hiệu quả ghim |
| NHÃN AI | đo so với nhãn do tác tử AI gán, chưa có nhãn người |
| THỨ CẤP | số của đơn vị khác, ghi tên nguồn và năm |
| GIẢ THUYẾT | chưa kiểm chứng (giá, mức sẵn lòng trả) |
| DÀN DỰNG | phòng xem: người thật bấm, tiền ảo |

## 1. Câu định vị

LiveLift giúp người bán livestream tự đo xem việc ghim một sản phẩm có thật sự làm khách bấm mua nhiều hơn, bằng cách bốc thăm bật/tắt theo từng khối 5 phút thay vì đoán theo tương quan.

## 2. Vấn đề, giải pháp và cách hoạt động

**Vấn đề.** Phút 30, người trợ live ghim sản phẩm B. Phút 35, lượt nhấp vào B tăng. Có thể do lệnh ghim, cũng có thể nền tảng vừa đẩy thêm người xem hoặc người dẫn vừa kể một câu chuyện hay. Người dẫn thường ghim lúc phòng đông, nên bảng số liệu so "lúc ghim" với "lúc không ghim" đo lẫn cả thời điểm ghim. Công cụ trên nền tảng tự mô tả là đo tương quan (THỨ CẤP: 罗盘 của 抖音, 08/06/2023, dùng chữ "相关性"). Người bán đi thuê sân nên không chia được người xem thành hai nhóm như A/B: cả phòng nhìn cùng một màn hình. Thứ chia được là thời gian.

**Giải pháp: thí nghiệm bật/tắt theo khối thời gian (switchback).**

1. **Chia phiên thành khối.** Phiên 90 phút có 16 khối, 8 BẬT và 8 TẮT (THẬT, lịch mẫu seed 42); khối đầu và cuối dài gấp đôi. Ranh giới khối bên trong xê dịch ±30 giây để người dẫn khó đoán lúc đổi khối.
2. **Bốc thăm và niêm phong lịch trước giờ live.** Máy bốc thăm khối nào BẬT, khối nào TẮT, rồi niêm phong lịch bằng dấu vân tay SHA-256: khoá bằng mã băm trước giờ live, không ai sửa lén được. Phiên chưa có lịch thì không bắt đầu phát được.
3. **Trong phiên.** Khối BẬT: ghim món theo lịch. Khối TẮT: hệ thống không can thiệp, đội làm như thường lệ. Cách ghim theo nền tảng: LiveLift bốc thăm; ở khối BẬT, Shopee ghim qua API (chưa nối), TikTok và Facebook ghim tay theo thẻ lịch; trong demo và phòng xem, máy tự ghim (autopilot).
4. **Sau phiên.** Chỉ số chính là Tỷ lệ nhấp (lượt nhấp hợp lệ / 1.000 giây·người xem), đo qua link chuyển hướng. Bỏ 60 giây đầu mỗi khối khi phân tích. Lõi so nhóm khối BẬT với nhóm khối TẮT bằng kiểm định ngẫu nhiên hoá và trả khoảng tin cậy 95%, hoặc câu "chưa đủ dữ liệu".

**Các màn chính.**

- **Bàn thí nghiệm** (`/phien/{id}`): theo lịch khối, nút "Ghim món của khối này", xem kết quả.
- **Màn người dẫn** (`/phien/{id}/nguoi-dan`): chỉ thời gian đã phát, sản phẩm đang ghim, giá, tồn kho (giao diện 2.0 thêm 3 câu hỏi mới nhất của khách); không có lịch, khối hay nhánh. Làm mù người dẫn chỉ ở mức một phần, vì người dẫn vẫn thấy món đang ghim.
- **Phòng xem** (`/xem/{mã}`): người thật dùng điện thoại vào xem một phiên dàn dựng, bấm mua bằng tiền ảo; không lưu thông tin cá nhân, chỉ lưu mã băm người xem. Nhãn DÀN DỰNG.
- **Tổng kết** (`/phien/{id}/tong-ket`): kết luận một trong ba chữ ĐỔI / GIỮ / ĐO THÊM. Phiên quá ngắn hoặc chưa đủ khối thì hiện ĐO THÊM.

## 3. Trạng thái sản phẩm

**Kiến trúc.** Lõi Python + FastAPI (`src/livelift/`) là nguồn sự thật duy nhất cho lịch bốc thăm, sự kiện, ước lượng và khoảng tin cậy. Mặt tiền `next/` (Next 16, cổng 3130) gọi lõi qua một proxy có danh sách đường cho phép; token truy cập lõi chỉ nằm ở máy chủ Next, không ra trình duyệt. Thư mục `web/` (Next 14) là di sản, không dùng để demo. Lưu trữ có ba chế độ: bộ nhớ, bộ nhớ kèm ảnh chụp định kỳ, và PostgreSQL ([`luu-tru-du-lieu.md`](luu-tru-du-lieu.md)).

**Mã nằm ở đâu (kiểm trên git ngày 02/12/2026).**

| Phần | Nhánh `main` (công khai) | PR nháp #7 `vong2/giao-dien-1910` (chưa merge) |
|---|---|---|
| Lõi FastAPI, bốc thăm, niêm phong lịch, ước lượng | Có | Có |
| Mặt tiền `next/`: bàn thí nghiệm, màn người dẫn, tổng kết, phòng xem dàn dựng | Có (PR #6, merge 18/10/2026) | Có, giao diện 2.0 |
| PostgreSQL | Có, 10 bản migration 0001–0010 (THẬT, đếm 19/10/2026) | Thêm migration 0011 tài khoản, script bật PostgreSQL bằng Docker |
| Tài khoản 3 vai (quản trị / người bán / chỉ xem) | Chưa | Có; tài khoản mới và giám khảo chạy chế độ demo tới khi xác minh |
| Trang tổng quan, phát mô phỏng liên tục | Chưa | Có |
| Live Desk minh hoạ (lớp minh hoạ chạy trong trình duyệt, không phải bàn thí nghiệm) | Có ở `/start`, `/desk` | Vẫn ở `/start`, `/desk`; việc gộp vào `/minh-hoa` đã được quyết nhưng chưa có trong mã đã commit |
| Trang giới thiệu | Bản của thành viên đội ở `/` | `/gioi-thieu` theo canon |

Nhánh `vong2/bac1-2010` (chỉ ở máy, chưa push) thêm phần chuẩn bị buổi thử nội bộ phòng xem: chế độ thử không vào số liệu, rút lui khi phòng đóng, chính sách bảo mật nội dung cho video, kiểm Origin cho lệnh ghi.

**Kiểm thử.** Bộ kiểm thử Python có 2.116 test thu thập được (2.089 nhanh, 17 cổng chậm, 10 trình duyệt); lần chạy đầy đủ ngày 27/09/2026 cho 2.114 đạt, 2 bỏ qua, 0 lỗi (THẬT, FACT-SHEET dòng "Bộ kiểm thử"). Các lần chạy sau đó trên nhánh Vòng 2 có ghi trong sổ tiến độ nhưng chưa vào FACT-SHEET, nên chưa trích ở đây. Sổ sự cố ghi 123 sự cố, mỗi sự cố có nguyên nhân gốc (THẬT, [`incident-log.md`](incident-log.md)).

**Demo.** Demo chạy trên phiên mẫu MÔ PHỎNG (gieo dữ liệu mẫu, phiên mang cờ `is_demo`) và phòng xem DÀN DỰNG có máy tự ghim. Video người dẫn do AI tạo luôn kèm nhãn "NGƯỜI DẪN AI · GIỌNG TỔNG HỢP"; lời người dẫn do máy chép mang nhãn "MÁY CHÉP LỜI".

**Giới hạn đã biết.**

- 0 phiên thí nghiệm với người bán thật, 0 phỏng vấn người bán (THẬT).
- Ghim qua API Shopee chưa nối; TikTok và Facebook chỉ ghim tay theo thẻ lịch.
- Làm mù người dẫn một phần: ở khối TẮT, món của khối BẬT trước có thể vẫn hiện, nên người dẫn có thể đoán nhánh. Phép so là cách ghim theo lịch của LiveLift với cách làm thường lệ, tính cả phản ứng của người dẫn.
- Ước lượng theo đơn hàng chưa có trong sản phẩm (mới gán đơn vào khối và đếm).
- Kế hoạch phân tích đăng ký trước ([`../PREREGISTRATION.md`](../PREREGISTRATION.md)) vẫn là bản mẫu, chưa khoá. Phải khoá trước phiên thật.
- Lõi chưa kiểm chủ phiên trên đường ghi, nên chỉ tài khoản thành viên đội được xác minh; chưa mở cho người bán ngoài dùng thật.
- Phòng xem: các phòng trên cùng một máy dùng chung một mã người xem; phiên thử có tick khối TẮT còn mang món của khối BẬT trước (không vào ước lượng chính).
- Bộ phân loại ý định từ bình luận là tín hiệu phụ: cùng thang 6 lớp, macro-F1 0,370 → 0,572 trên 393 bình luận thật của 3 buổi (NHÃN AI, chưa có nhãn người).

## 4. Tiến độ AISC'26

| Mốc | Ngày | Đã xảy ra (theo tệp) |
|---|---|---|
| Nộp hồ sơ Vòng 1 | 14/09/2026 | Đã nộp. Bản nộp còn vài số cũ; nhóm đã soạn trang đính chính cho Vòng 2 |
| Nộp slide Vòng 2 (`AISC26-0039-LiveLift_Slide`) | 23:59 19/10/2026 | Đã nộp bản K8 (29 trang) lúc 19:00 19/10, sau 3 vòng soát độc lập |
| Thử nội bộ phòng xem | 20:00 20/10/2026 | Đã chuẩn bị (nhánh `vong2/bac1-2010`, hướng dẫn ở [`HUONG-DAN-PHONG-XEM.md`](HUONG-DAN-PHONG-XEM.md)). Kết quả buổi thử: chưa cập nhật |
| Thi Vòng 2 tại UIT (15' + 5' hỏi đáp) | 22/10/2026 | Kịch bản thuyết trình và phân công 3 người đã soạn 20–21/10. Kết quả: chưa cập nhật |
| Nộp poster và đoạn giới thiệu (`AISC26-0039-LiveLift_Poster`) | 23:59 25/10/2026 | Tệp in A0 dựng ngày 21/10. Việc nộp: chưa cập nhật |
| Bình chọn poster Vòng 3 (20% điểm chung kết) | 01–10/11/2026 | Chưa cập nhật |
| Chung kết (bắt buộc demo nối cơ sở dữ liệu) | khoảng 20/11 đến đầu 12/2026 (ước tính) | Chưa cập nhật |

Sổ tiến độ của đội dừng ở 22:50 ngày 19/10/2026; sau ngày đó không có ghi chép về kết quả các vòng. Người viết hồ sơ cần hỏi trưởng nhóm trước khi ghi kết quả Vòng 2, Vòng 3 hay chung kết.

## 5. Nghiên cứu nền tảng của dự án

Song song với sản phẩm, nhóm làm một nghiên cứu nền tảng để kiểm tra phương pháp bằng dữ liệu công khai và mô phỏng. Nghiên cứu chỉ dùng dữ liệu tải công khai, các thí nghiệm có thiết kế ghi trước khi chạy, mọi sai lệch so với thiết kế được ghi lại, và mỗi đợt kết quả được một tác tử độc lập tính lại từ dữ liệu thô.

**5.1. Sai lệch do thời điểm ghim trên dữ liệu công khai.**

- *Douyin* (9.641 lượt giới thiệu sản phẩm, 418 phiên, 23 người dẫn; dữ liệu công bố công khai của một nghiên cứu năm 2025). Dữ liệu không có cột ghim, nên nhóm đặt lần ghim giả lập không có tác động. Nếu người dẫn ghim lúc phòng đông hơn trung vị, bảng so sánh vẫn báo +56,9% (KTC 95% +37,3% đến +77,0%) dù tác động thật bằng 0 (QUAN SÁT · ghim giả lập). Lịch bốc thăm khối 5 phút trên cùng dữ liệu báo nhầm 5,1%; khi cấy tác động +30%, ước lượng trung bình +30,5%, khoảng tin cậy phủ đúng 95,2% số lần. Kết quả ngược chiều, nhóm báo thẳng: trên dữ liệu này, chia doanh số cho số người xem xoá gần hết sai lệch (còn −3,0%).
- *KuaiLive, phép thử giả dược chia đôi người xem* (1.453 phòng live, chia ngẫu nhiên người xem mỗi phòng thành hai nửa, 10 lần): nửa A quyết định lúc ghim, nửa B dùng để đo. Với tác động bằng 0, người dẫn ghim theo lượng người xem cho bảng so sánh +21,5% mỗi người xem (KTC 95% 17,0–26,1%), và chia theo người xem không xoá được sai lệch này. Sáu cách hiệu chỉnh theo thời gian, chạy sau khi xem dữ liệu, cho kết quả từ −14,5 đến +10,5% trên cùng dữ liệu không có tác động: không cách nào sửa được cho cả hai kiểu người dẫn. Lịch bốc thăm cho ước lượng trung bình 0,2%, báo nhầm 4,6% ở các thí nghiệm 3 phòng; cấy +30% thì ước lượng 30,3%, phủ 95,4% (QUAN SÁT · ghim giả lập). Dữ liệu mỏng nên lực phát hiện ở thí nghiệm 3 phòng chỉ 4,1%.

**5.2. Mô phỏng.**

- *LiveRoomSim của sản phẩm* (lưới 40 ô × 200 lần lặp × 3 phiên × 120 phút, MÔ PHỎNG): khi không có tác động, báo nhầm trung bình 4,3% (mức cho phép 5%; từng kịch bản 0,5–7,5%, riêng khối 5 phút 4,5–6%). Với tác động +30%, khối 5 phút bắt được 95% số lần, khối 10 phút 63%. Dư âm nửa đời 300 giây làm ước lượng lệch −46%, bỏ 180 giây đầu khối còn −35%, luôn lệch về phía 0. Khi nền tảng đẩy thêm khách, tổng lượt nhấp tăng khoảng +52% trong khi tác động thật là +30%; ước lượng của LiveLift lệch −0,6%.
- *Cỡ mẫu cần thiết* (MÔ PHỎNG): với lực 80%, ba phiên 2 giờ chỉ phát hiện được tác động từ 21,7% đến 38,2% so với tỷ lệ nhấp nền, tuỳ mức dao động của nhu cầu. Tác động nhỏ hơn cần nhiều phiên hơn.

**5.3. So với các thiết kế switchback đã công bố (E13, MÔ PHỎNG).** Nhóm cài lại các thiết kế và phép phân tích của các nghiên cứu đã công bố (Bojinov và cs.; Hu và Wager; Liu và Zhong; Xiong và cs.; Ni và cs.; lịch xen kẽ cố định; so sánh giữa các phiên) rồi chạy trên cùng 40 kịch bản, 30.000 lần lặp.

- Thiết kế của LiveLift hợp lệ: báo nhầm trung bình 5,2% trên 8 kịch bản không có tác động phân biệt nhau, cao nhất 6,4%.
- Ở quy mô một người bán, phép phân tích của LiveLift có lực phát hiện cao nhất trong các thiết kế hợp lệ và sai số nhỏ nhất khi tính trung bình qua các mức dư âm (khi không có dư âm, lịch xen kẽ cố định có thể chính xác hơn). Các thiết kế dùng ước lượng Horvitz–Thompson hợp lệ nhưng sai số gấp 2,4–9 lần.
- Khi mọi thiết kế dùng chung một cách phân tích, chúng gần nhau (sai số gấp 1,0–1,5 lần ở kịch bản phòng live): phần lớn khác biệt nằm ở cách phân tích, không ở luật bốc thăm.
- Lịch xen kẽ cố định báo nhầm 30% khi nhu cầu có chu kỳ 10 phút.
- Khi có dư âm, mọi thiết kế so trung bình (kể cả của LiveLift) đo thấp tác động toàn phần khoảng 20–34%; chúng đo tác động trực tiếp trong khối.

**5.4. Độ dài khối (E16, MÔ PHỎNG; 36 ô, 27.000 lần lặp).** Ba cấu hình đều hợp lệ (báo nhầm cao nhất 5,6% / 6,0% / 5,5%). Khối 5 phút có ràng buộc chuyển tiếp (cấu hình đang dùng) và khối 5 phút không ràng buộc gần như bằng nhau (sai số chênh 0,9%). Khối 10 phút không giúp: ở 3 phiên, lực phát hiện thấp hơn khi nhu cầu dai (0,397 so với 0,418 ở kịch bản phòng live; 0,272 so với 0,388 ở kịch bản nhu cầu rất dai), và với 1 phiên thì không bao giờ bác bỏ được. Nhóm giữ khối 5 phút.

**5.5. Khán giả là tác tử ngôn ngữ (E15, MÔ PHỎNG, 20 thế giới).** Người xem là tác tử mô hình ngôn ngữ (Qwen3-4B), không phải người. Hiệu quả ghim thật trong các thế giới này trung bình 12,3% (KTC 95% 2,1–23,0%). Bảng so sánh của người dẫn chạy theo lượt nhấp lệch −14,7 điểm phần trăm khi phân tầng theo 5 phút, nhưng lệch +33,8 điểm khi gộp thô (cách gộp này chạy sau khi xem kết quả): chiều sai phụ thuộc cách tính, người bán không biết mình đang ở phía nào. Lịch bốc thăm của LiveLift phủ đúng 20/20 thế giới, nhưng khoảng tin cậy rất rộng. Giới hạn: phòng tác tử không có cao điểm đầu phiên như phòng thật (0,97 so với 3,38 ở KuaiLive), 4 trong 24 thế giới đã thiết kế chưa chạy vì ngân sách.

**5.6. Kiểm tra với bình luận thật của người xem (E17, dữ liệu công khai KuaiLive-M3).** 8.281.921 bình luận, 668.995 phòng có bình luận (QUAN SÁT). Quy tắc tiến hành đặt trước không đạt: chỉ 65 phòng bán hàng có từ 20 bình luận liên quan mua hàng, cần 300, nên phần so sánh phòng thật chưa chạy được. Máy phân biệt bình luận thật với bình luận tác tử gần như hoàn toàn (AUC 0,994, KTC 95% 0,987–0,998; MÔ PHỎNG so với QUAN SÁT): khoảng 98–99% bình luận tác tử là câu hỏi sản phẩm, trong khi ở phòng bán hàng thật chỉ khoảng 22,2% bình luận liên quan mua hàng (NHÃN AI). Nhãn người chưa thu: bộ gán nhãn cho 2 người đã soạn xong, mỗi người khoảng 8–10 giờ.

**Giới hạn trung thực của phần nghiên cứu.**

- Chưa có lần ghim thật, người dẫn thật hay người bán thật nào. Mọi tác động trong mục này là mô phỏng, cấy vào dữ liệu thật, hoặc quan sát trên dữ liệu công khai.
- Dữ liệu công khai không có sự kiện ghim; KuaiLive dùng tương tác thay cho lượt nhấp.
- Một lượt phản biện mù độc lập (tác tử AI đóng vai người phản biện, không phải hội đồng thật) đánh giá bản viết nghiên cứu ở mức "nghiêng về chưa đạt". Lý do chính: chưa có phiên thử thật tại hiện trường với người bán. Bằng chứng giá trị nhất tiếp theo, theo chính lượt phản biện đó, là 6–12 phiên người bán thật có lịch niêm phong.

## 6. Chi phí và lưu trữ dữ liệu

- **Dữ liệu.** Nghiên cứu chỉ dùng bộ dữ liệu tải công khai (Douyin trên Mendeley Data, KuaiLive, KuaiLive-M3 trên Hugging Face, Open Bandit Dataset), tôn trọng giấy phép phi thương mại của từng bộ và không phân phối lại dữ liệu gốc. Nhóm không xin dữ liệu riêng từ tác giả nào.
- **Thông tin cá nhân.** Bình luận được bỏ mã người dùng, @tên, đường link và dãy số dài ngay khi nạp; văn bản bình luận gốc không vào git. Phòng xem không lưu thông tin cá nhân, chỉ lưu mã băm người xem. Tệp nhãn nằm ngoài git.
- **Nền tảng.** Chỉ dùng API chính thức của nền tảng, không cào. Token không ra trình duyệt. Riêng lô 19.126 bình luận công khai của 16 buổi live (QUAN SÁT) được tải bằng yt-dlp trước 17/09/2026; từ 17/09 nhóm chỉ dùng API chính thức.
- **Chi phí tính toán của nghiên cứu** (THẬT, theo sổ chi phí đến 18/11/2026): khoảng 65 USD gọi API mô hình ngôn ngữ và khoảng 20 USD máy chủ tính toán đám mây.
- **Giá sản phẩm** là GIẢ THUYẾT, chưa phỏng vấn người bán nào: gói Pro dự kiến 990.000 đ/tháng, gói Agency 3.900.000 đ/tháng. Tổng ngân sách triển khai chưa chốt.

## 7. Việc tiếp theo

1. **Phiên thử thật với người bán: 6–12 phiên có lịch niêm phong.** Đây là bằng chứng giá trị nhất còn thiếu. Trước đó: khoá kế hoạch phân tích đăng ký trước, xin phê duyệt đạo đức nếu thí nghiệm có người tham gia, làm kiểm chủ phiên trên đường ghi để người bán ngoài dùng được.
2. **Nhãn người.** Hai người gán nhãn độc lập cho bộ E17 (bình luận thật, phép thử mù thật hay tác tử, khoảng 8–10 giờ mỗi người) và bộ E15 (300 lý do nhấp, khoảng 1 giờ mỗi người), để thay NHÃN AI bằng nhãn người.
3. **Nối API ghim Shopee** cho khối BẬT; giữ thẻ lịch ghim tay cho TikTok và Facebook.
4. **Phỏng vấn người bán** về cách ghim hiện nay và mức sẵn lòng trả; số mới vào FACT-SHEET trước khi dùng.
5. **Sản phẩm:** merge PR nháp #7 sau khi qua đủ cổng (CI xanh, người duyệt độc lập, quét bí mật); thêm ước lượng theo đơn hàng; sửa mã người xem riêng cho từng phòng xem; mở phòng xem cho người ngoài nhóm.

## 8. Số liệu dùng được cho hồ sơ

Chỉ dùng số trong bảng này, kèm nhãn và điều kiện. Số không có ở đây thì thêm vào FACT-SHEET trước.

| Khẳng định | Số | Nhãn | Nguồn |
|---|---|---|---|
| Phiên thí nghiệm với người bán thật | 0 phiên | THẬT | `docs/canon/so.yaml` (`phien_nguoi_ban_that`) |
| Phỏng vấn người bán | 0 | THẬT | `docs/canon/so.yaml` (`phong_van`) |
| Phiên 90 phút chia khối | 16 khối, 8 BẬT / 8 TẮT | THẬT | `docs/canon/so.yaml` (`phien_90_khoi`) |
| Báo nhầm khi không có tác động (12 kịch bản) | trung bình 4,3% (0,5–7,5%; mức cho phép 5%) | MÔ PHỎNG | `docs/canon/so.yaml` (`bao_nham_tb`, `bao_nham_dai`) |
| Lực phát hiện tác động +30% | 95% với khối 5 phút; 63% với khối 10 phút | MÔ PHỎNG | `docs/canon/so.yaml` (`luc_khoi_5p`, `luc_khoi_10p`) |
| Dư âm nửa đời 300 giây | lệch −46% → −35% khi bỏ 180 giây đầu khối | MÔ PHỎNG | `docs/canon/so.yaml` (`du_am_h300`) |
| Nền tảng đẩy thêm khách | tổng lượt nhấp +52% so với tác động +30%; LiveLift lệch −0,6% | MÔ PHỎNG | `docs/canon/so.yaml` (`day_khach_beta05`) |
| Hiệu chuẩn A/A (chỉ ở chú thích) | 3,50% (7/200) | MÔ PHỎNG | `docs/canon/so.yaml` (`aa_hieu_chuan`) |
| Bộ phân loại ý định, cùng thang 6 lớp | macro-F1 0,370 → 0,572 (393 bình luận, 3 buổi) | NHÃN AI | `docs/canon/so.yaml` (`nlp_6_lop`) |
| Bộ kiểm thử Python | 2.116 test thu thập; 2.114 đạt, 2 bỏ qua, 0 lỗi (27/09/2026) | THẬT | `docs/competition/FACT-SHEET.md` (dòng "Bộ kiểm thử") |
| Sổ sự cố | 123 sự cố có nguyên nhân gốc | THẬT | `docs/canon/so.yaml` (`su_co`) |
| Giá gói Pro / Agency | 990.000 / 3.900.000 đ/tháng | GIẢ THUYẾT | `docs/canon/so.yaml` (`gia_pro`, `gia_agency`) |
| Thương mại điện tử Việt Nam nửa đầu 2026 | 264,8–291,6 nghìn tỷ đồng (YouNet ECI; Metric) | THỨ CẤP | `docs/canon/so.yaml` (`tmdt_vn_h1_2026`) |
| Content commerce Đông Nam Á (live, video ngắn, tiếp thị liên kết) | 37% GMV sàn (Momentum Works, 2026) | THỨ CẤP | `docs/canon/so.yaml` (`dna_content_commerce`) |
| Douyin, người dẫn ghim lúc phòng đông, tác động thật bằng 0 | bảng so sánh báo +56,9% (KTC 95% +37,3% đến +77,0%) | QUAN SÁT · ghim giả lập | nghiên cứu nền tảng, báo cáo E0 |
| Douyin, lịch bốc thăm khối 5 phút | báo nhầm 5,1%; cấy +30% thì ước lượng +30,5%, phủ 95,2% | QUAN SÁT · ghim giả lập | nghiên cứu nền tảng, báo cáo E0 |
| KuaiLive, người dẫn ghim theo lượng người xem, tác động bằng 0 | +21,5% mỗi người xem (KTC 95% 17,0–26,1%) | QUAN SÁT · ghim giả lập | nghiên cứu nền tảng, báo cáo E10 |
| KuaiLive, sáu cách hiệu chỉnh thời gian | từ −14,5 đến +10,5% trên cùng dữ liệu không có tác động | QUAN SÁT · ghim giả lập | nghiên cứu nền tảng, báo cáo E11 |
| KuaiLive, lịch bốc thăm | báo nhầm 4,6%; cấy +30% thì 30,3%, phủ 95,4% | QUAN SÁT · ghim giả lập | nghiên cứu nền tảng, báo cáo E10 |
| Cỡ mẫu: 3 phiên 2 giờ, lực 80% | phát hiện tác động 21,7–38,2% | MÔ PHỎNG | nghiên cứu nền tảng, bảng lực |
| So với thiết kế đã công bố | LiveLift báo nhầm 5,2% (cao nhất 6,4%); thiết kế Horvitz–Thompson sai số gấp 2,4–9 lần | MÔ PHỎNG | nghiên cứu nền tảng, báo cáo E13 |
| Lịch xen kẽ cố định khi nhu cầu có chu kỳ 10 phút | báo nhầm 30% | MÔ PHỎNG | nghiên cứu nền tảng, báo cáo E13 |
| Khán giả tác tử ngôn ngữ | 20 thế giới; lịch bốc thăm phủ 20/20 | MÔ PHỎNG | nghiên cứu nền tảng, báo cáo E15 |
| Máy phân biệt bình luận thật với bình luận tác tử | AUC 0,994 | MÔ PHỎNG so với QUAN SÁT | nghiên cứu nền tảng, báo cáo E17 |

**Số và câu không được dùng:** xem khoá `tu_cam` trong [`canon/thuat-ngu.yaml`](canon/thuat-ngu.yaml) và các dòng "KHÔNG DÙNG" trong FACT-SHEET. Không viết "kế hoạch đã khoá" (kế hoạch phân tích còn là bản mẫu) và không viết làm mù người dẫn mà thiếu chữ "một phần".
