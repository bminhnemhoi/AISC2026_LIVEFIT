# Kịch bản video Vòng loại — 4 phút (yêu cầu BTC: 3–5 phút)

BTC **không có mẫu video**. Thông báo số 3 chỉ yêu cầu: trình bày ý tưởng, quy trình xử lý/phân tích dữ liệu, demo mô hình/ứng dụng, kết quả hỗ trợ ra quyết định. Upload YouTube (Unlisted) hoặc Drive (ai có link đều xem được), **dán link vào Phụ lục báo cáo**.

**Cách quay nhanh nhất:** 6–7 slide + quay màn hình demo bằng OBS / Xbox Game Bar (Win+Alt+R) / Loom, một người đọc lời thoại. Không cần quay mặt. Xuất MP4 1080p.

> Số liệu dưới đây lấy từ issue #9 (Minh). Trước khi quay phải **đối chiếu với `docs/CAP-NHAT-12-2026.md`** và giữ đúng nhãn MÔ PHỎNG / QUAN SÁT. Số nào chưa khớp thì bỏ, không đoán.

| Thời gian | Màn hình | Lời thoại (đọc gần nguyên văn) |
|---|---|---|
| **0:00–0:20** | Slide bìa: tên đề tài, đội Fprinciples, ĐH Tôn Đức Thắng | "Chào hội đồng, đội Fprinciples đến từ Đại học Tôn Đức Thắng, với đề tài: Phát hiện lift ảo trên bảng điều khiển livestream bán hàng." |
| **0:20–0:55** | Slide **Bài toán**: hình phòng live + dashboard "ghim → +X% lượt bấm" | "Người bán livestream nhìn dashboard và kết luận ghim sản phẩm làm tăng lượt bấm. Nhưng người dẫn thường ghim đúng lúc phòng đông. Con số trên dashboard trộn tác động thật của thẻ ghim với tác động của thời điểm ghim. Chúng em gọi phần trộn này là lift ảo. Câu hỏi của người bán là: có nên tiếp tục ghim sản phẩm này không?" |
| **0:55–1:40** | Slide **Dữ liệu**: bảng 3 nguồn (tên, quy mô, giấy phép) + 1 hình EDA | "Chúng em dùng dữ liệu công khai: log tương tác KuaiLive, bình luận thật KuaiLive-M3, và dữ liệu giới thiệu sản phẩm trên Douyin. Dữ liệu đã ẩn danh khi nạp. [Nói 1 phát hiện EDA, ví dụ phân phối thời gian ở lại lệch phải: trung vị chỉ vài giây nhưng nhóm gắn bó ở lại vài phút.]" |
| **1:40–2:40** | Slide **Phương pháp**: sơ đồ 3 bước: placebo → so sánh cách hiệu chỉnh → lịch bốc thăm 5 phút | "Ý chính là thực nghiệm placebo: chia đôi người xem, nên tác động thật bằng 0, và mọi mức tăng đo được đều là sai lệch. Trên nền đó, chúng em so dashboard với các cách hiệu chỉnh: hiệu ứng cố định, spline thời gian, học máy kép. Cuối cùng là lịch bốc thăm 5 phút có niêm phong, phân tích bằng kiểm định ngẫu nhiên hóa. Thước đo là tỷ lệ báo nhầm, độ lệch và lực phát hiện." |
| **2:40–3:25** | Slide **Kết quả**: 1 bảng hoặc 1 biểu đồ cột | "Khi tác động thật bằng 0, luật ghim theo lượng người xem vẫn cho lift khoảng +21,5%. Sáu cách hiệu chỉnh cho kết quả từ −14,5% đến +10,5%, không cách nào đúng cho cả hai kiểu người dẫn. Lịch bốc thăm giữ tỷ lệ báo nhầm quanh 5%. [Nói rõ: số nào quan sát, số nào mô phỏng.]" |
| **3:25–4:05** | **Quay màn hình demo** dashboard: nạp log → phần lift ảo → lịch phiên sau → kết luận ĐỔI / GIỮ / ĐO THÊM | "Đây là sản phẩm cho người bán: nạp log phiên, hệ thống tách phần lift có thể do thời điểm ghim, tạo lịch bốc thăm cho phiên sau và đưa ra kết luận đổi, giữ hay đo thêm." *(Chỉ quay phần đã chạy được.)* |
| **4:05–4:30** | Slide **Hạn chế + hướng phát triển** | "Hạn chế: chưa thử với người bán thật, một phần kết quả là mô phỏng, dữ liệu đến từ nền tảng Trung Quốc. Hướng tiếp theo: chạy thử nghiệm thật với người bán Việt Nam. Cảm ơn hội đồng." |

## Checklist trước khi upload
- [ ] Độ dài **từ 3:00 đến 5:00** (tính cả slide bìa)
- [ ] Nghe rõ tiếng, không vang, không nhạc nền át giọng
- [ ] Chữ trên slide đọc được ở 1080p
- [ ] Mọi số trong video **khớp báo cáo**
- [ ] YouTube: chế độ **Không công khai (Unlisted)**, tiêu đề `HDSC2026 - Fprinciples - Phat hien lift ao`
- [ ] Mở link bằng **tab ẩn danh** xem được
- [ ] Gửi link cho người ghép báo cáo để chèn vào **Phụ lục**
