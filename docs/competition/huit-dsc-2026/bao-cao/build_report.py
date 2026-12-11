"""Dựng báo cáo HUIT DSC 2026 trên file mẫu của BTC.  python build_report.py"""
from __future__ import annotations

import copy
from pathlib import Path

import docx
import pandas as pd
from docx.shared import Pt

from docx_helpers import Writer, remove

ROOT = Path(__file__).resolve().parent.parent
TPL = ROOT / "mau_bao_cao_huit_data_2026-20261202141926-2d54.docx"
OUT = ROOT / "bao-cao" / "HDSC2026_NgoBinhMinh_PhatHienLiftAo.docx"
H = ROOT / "bao-cao" / "hinh"
R = ROOT / "thuc-nghiem" / "ket-qua"
REPO = "https://github.com/bminhnemhoi/AISC2026_LIVEFIT"
VIDEO = "[DÁN LINK VIDEO YOUTUBE/DRIVE VÀO ĐÂY]"

obs = pd.read_csv(R / "quan-sat-tong-hop.csv")
sb = pd.read_csv(R / "switchback-tong-hop.csv")


def pc(x, sign=True, d=1):
    s = f"{x * 100:+.{d}f}" if sign else f"{x * 100:.{d}f}"
    return s.replace(".", ",") + "%"


def O(host, tau, m, col="mean_est"):
    return float(obs[(obs.host == host) & (obs.tau == tau) & (obs.method.str.startswith(m))][col].iloc[0])


def SB(block, tau, col):
    return float(sb[(sb.block == block) & (sb.tau == tau)][col].iloc[0])


TITLE = "PHÁT HIỆN \"LIFT ẢO\" TRÊN BẢNG ĐIỀU KHIỂN LIVESTREAM BÁN HÀNG: ĐO SAI LỆCH THỜI ĐIỂM GHIM SẢN PHẨM VÀ ĐỀ XUẤT LỊCH THỬ NGHIỆM BỐC THĂM"

d = docx.Document(TPL)
body = d.element.body
els = list(body.iterchildren())

# ------------------------------------------------------------------ trang bìa
P = d.paragraphs
P[5].runs[0].text = TITLE
P[5].runs[0].font.size = Pt(15)
P[7].runs[1].text = "Không có"
import json
_TV = json.load(open(ROOT / "bao-cao" / "thong-tin-doi.json", encoding="utf-8"))  # file cục bộ, không đẩy lên git
P[8].runs[2].text = _TV["nhom_truong"]
P[9].runs[1].text = _TV["thanh_vien"][0]
P[10].runs[0].text = "                              " + _TV["thanh_vien"][1]
extra = copy.deepcopy(P[10]._p)
P[10]._p.addnext(extra)
docx.text.paragraph.Paragraph(extra, P[10]._parent).runs[0].text = "                              " + _TV["thanh_vien"][2]
P[11].runs[0].text = "TP. Hồ Chí Minh, tháng 12 năm 2026"
unit = copy.deepcopy(P[6]._p)
P[6]._p.addnext(unit)
up = docx.text.paragraph.Paragraph(unit, P[6]._parent)
r = up.add_run("Đội thi: Fprinciples – Trường Đại học Tôn Đức Thắng (đội khách mời)")
r.bold = True; r.font.size = Pt(13)
up.alignment = 1

# ------------------------------------------------------------------ xoá nội dung mẫu
front_end = els[27]          # đoạn chứa ngắt section của phần đầu
sect_final = els[89]         # sectPr cuối
for el in els[13:27] + els[28:89]:
    remove(el)

# ================================================================== PHẦN ĐẦU
w = Writer(d, front_end)
w.h1("LỜI CAM ĐOAN")
w.p("Chúng em là các thành viên đội Fprinciples, Trường Đại học Tôn Đức Thắng, xin cam đoan báo cáo "
    "\"Phát hiện lift ảo trên bảng điều khiển livestream bán hàng\" là sản phẩm do nhóm thực hiện cho cuộc thi "
    "HUIT Data Science Challenge 2026. Đề tài được phát triển từ dự án LiveLift do chính nhóm xây dựng trước đó; "
    "dự án này chưa tham dự và chưa đạt giải ở bất kỳ cuộc thi nào. Phần đóng góp mới của đề tài được nêu rõ tại "
    "mục Phần III.2 và Phụ lục 3.")
w.p("Các số liệu trong báo cáo được sinh từ mã nguồn công khai của nhóm và có thể chạy lại bằng các lệnh ghi kèm. "
    "Những kết quả có được từ mô phỏng được ghi rõ nhãn MÔ PHỎNG; nhóm không trình bày kết quả mô phỏng như kết quả "
    "thử nghiệm với người bán thật. Dữ liệu bên ngoài, thư viện và công trình của tác giả khác đều được trích dẫn.")
w.p("Khai báo công cụ: nhóm sử dụng trợ lý AI Claude (Anthropic) để hỗ trợ rà soát mã nguồn, soạn thảo và định dạng "
    "văn bản, dựng video giới thiệu. Thiết kế nghiên cứu, lựa chọn phương pháp, kiểm tra số liệu và kết luận do nhóm "
    "chịu trách nhiệm. Nếu có sai phạm, nhóm xin hoàn toàn chịu trách nhiệm trước Ban Tổ chức.")
w.p("TP. Hồ Chí Minh, ngày 06 tháng 12 năm 2026", align="center")
w.p("Đại diện nhóm – Nhóm trưởng: Ngô Bình Minh", align="center")
w.page_break()

w.h1("LỜI CẢM ƠN")
w.p("Nhóm chân thành cảm ơn Ban Tổ chức cuộc thi HUIT Data Science Challenge 2026 và Khoa Công nghệ Thông tin, "
    "Trường Đại học Công Thương TP. Hồ Chí Minh đã tạo sân chơi học thuật và cho phép các đội khách mời tham dự. "
    "Nhóm cảm ơn Trường Đại học Tôn Đức Thắng, các thầy cô đã truyền đạt nền tảng về thống kê, học máy và khoa học dữ liệu.")
w.p("Nhóm cũng cảm ơn các tác giả đã công bố bộ dữ liệu KuaiLive và các công trình về thiết kế thí nghiệm switchback, "
    "suy luận nhân quả mà đề tài kế thừa. Do thời gian thực hiện ngắn, báo cáo khó tránh khỏi thiếu sót; nhóm rất mong "
    "nhận được góp ý của Hội đồng giám khảo.")
w.page_break()

w.h1("DANH MỤC CÁC TỪ VIẾT TẮT")
w.table(["Từ viết tắt", "Cụm từ đầy đủ", "Diễn giải tiếng Việt"], [
    ["A/A", "A/A test", "Thử nghiệm hai nhánh giống hệt nhau, dùng kiểm tra tỷ lệ báo nhầm"],
    ["ATE", "Average Treatment Effect", "Tác động nhân quả trung bình"],
    ["DML", "Double/Debiased Machine Learning", "Học máy kép (khử chệch)"],
    ["EDA", "Exploratory Data Analysis", "Phân tích khám phá dữ liệu"],
    ["FE", "Fixed Effects", "Hiệu ứng cố định"],
    ["FPR", "False Positive Rate", "Tỷ lệ báo nhầm (sai lầm loại I)"],
    ["GLM", "Generalized Linear Model", "Mô hình tuyến tính tổng quát"],
    ["KTC", "Confidence Interval", "Khoảng tin cậy"],
    ["MDE", "Minimum Detectable Effect", "Tác động nhỏ nhất phát hiện được"],
    ["RMSE", "Root Mean Squared Error", "Căn bậc hai sai số bình phương trung bình"],
    ["TMĐT", "–", "Thương mại điện tử"],
], "Danh mục từ viết tắt", widths=[2.6, 5.6, 7.6], source=None)
w.page_break()
w.h1("DANH MỤC HÌNH ẢNH")
w.toc('TOC \\h \\z \\c "Hình"')
w.h1("DANH MỤC BẢNG BIỂU")
w.toc('TOC \\h \\z \\c "Bảng"')
w.page_break()
mp = w.p("**MỤC LỤC**", align="center", indent=False)
mp.runs[0].font.size = Pt(16)
w.toc('TOC \\o "1-4" \\h \\z \\u')

# ================================================================== NỘI DUNG CHÍNH
w.anchor = sect_final
F = {}  # số hình
T = {}  # số bảng

w.h1("PHẦN I: MỞ ĐẦU")
w.h2("1. Giới thiệu đề tài")
w.p("Livestream bán hàng là kênh bán hàng phát triển nhanh tại Việt Nam và Đông Nam Á. Trong mỗi phiên live, người "
    "dẫn liên tục *ghim* sản phẩm (đưa thẻ sản phẩm lên màn hình để người xem bấm mua). Sau phiên, người bán mở bảng "
    "điều khiển (dashboard) của nền tảng và so lượt bấm khi sản phẩm được ghim với khi không ghim để quyết định có nên "
    "tiếp tục chiến lược ghim đó hay không.")
w.p("Vấn đề là người dẫn **không ghim ngẫu nhiên**: họ ghim đúng lúc phòng đang đông người hoặc khi bình luận đang sôi "
    "nổi. Những thời điểm đó vốn đã có nhiều lượt bấm, dù có ghim hay không. Con số trên dashboard vì vậy trộn hai thành "
    "phần: tác động thật của thẻ ghim và tác động của *thời điểm* ghim. Nhóm gọi phần chênh lệch sai do thời điểm gây ra "
    "là **\"lift ảo\"**.")
w.p("Đề tài định lượng lift ảo bằng thực nghiệm placebo (tác động thật được đặt bằng 0, nên mọi mức tăng đo được đều là "
    "sai lệch), đánh giá năm cách hiệu chỉnh quan sát thông dụng, và đề xuất lịch thử nghiệm bốc thăm theo khối thời gian "
    "(switchback) cùng sản phẩm phần mềm giúp người bán đo đúng. Kết quả hướng tới là một bộ bằng chứng định lượng và một "
    "quy trình ra quyết định ĐỔI / GIỮ / ĐO THÊM có kiểm soát sai lầm.")
w.h2("2. Lý do chọn đề tài")
w.p("Thứ nhất, quyết định ghim sản phẩm nào, ghim bao lâu là quyết định lặp lại hằng ngày của người bán, ảnh hưởng trực "
    "tiếp tới doanh thu. Nghiên cứu của Xie, Sharma và Mehra (2025) trên dữ liệu hai nền tảng Trung Quốc cho thấy thời lượng "
    "trình bày sản phẩm có quan hệ với doanh thu sản phẩm và doanh thu cả phiên [9], tức đây là biến số có giá trị kinh tế.")
w.p("Thứ hai, cách đo phổ biến hiện nay (so sánh trên dashboard) không phân biệt được tương quan với nhân quả. Các nền tảng "
    "lớn có hạ tầng thử nghiệm A/B cho người dùng, nhưng một phiên live chỉ có **một luồng phát**, không chia được người xem "
    "thành hai nhóm cùng lúc. Người bán nhỏ vì thế thiếu công cụ đo tác động đúng phương pháp.")
w.p("Thứ ba, các phương pháp hiệu chỉnh quan sát (hiệu ứng cố định, spline thời gian, học máy kép) thường được xem là "
    "\"đủ tốt\"; tuy nhiên chúng chỉ đúng khi mọi yếu tố gây nhiễu đều quan sát được. Đề tài kiểm tra trực tiếp giả định này "
    "trong bối cảnh livestream và chỉ ra khi nào nó thất bại.")
w.h2("3. Tổng quan tài liệu")
w.p("Các công trình liên quan được chia thành bốn nhóm hướng nghiên cứu (Bảng tổng hợp bên dưới).")
w.p("**(a) Thiết kế thí nghiệm switchback.** Bojinov, Simchi-Levi và Zhao (2023) xây dựng khung thiết kế và phân tích "
    "switchback tối ưu theo minimax, đưa ra quy tắc chọn độ dài khối khi có hiệu ứng kéo dài (carryover) và suy luận bằng "
    "ngẫu nhiên hoá [1]. Hu và Wager (2022) phân tích switchback dưới giả định trộn hình học, đề xuất bỏ đầu khối (burn-in) "
    "thay cho khoảng nghỉ [2]. Bojinov và Shephard (2019) định nghĩa các đại lượng nhân quả cho thí nghiệm chuỗi thời gian "
    "[3]. Xiong, Chin và Taylor (2024) đề xuất switchback dựa trên dữ liệu với ranh giới khối linh hoạt [4]. Các công trình "
    "này chủ yếu áp dụng cho chợ hai phía (gọi xe, giao đồ ăn) với dữ liệu lớn; chưa có kết quả cho một phòng livestream "
    "đơn lẻ với vài chục đến vài trăm người xem.")
w.p("**(b) Suy luận nhân quả từ dữ liệu quan sát.** Học máy kép (DML) của Chernozhukov và cộng sự (2018) ước lượng tác động "
    "khi có nhiều biến kiểm soát, với điều kiện mọi biến gây nhiễu đều được quan sát [5]. Lin (2013) bàn về hiệu chỉnh hồi quy "
    "trong dữ liệu thực nghiệm [6]. Điểm chung: khi yếu tố gây nhiễu không quan sát được (ví dụ độ \"nóng\" của phòng mà người "
    "dẫn cảm nhận nhưng hệ thống không ghi lại), các phương pháp này không bảo đảm khử chệch.")
w.p("**(c) Thực hành thử nghiệm trực tuyến.** Kohavi, Tang và Xu (2020) tổng hợp nguyên tắc thử nghiệm có kiểm soát trên "
    "nền tảng số, trong đó có kiểm tra A/A và tỷ lệ báo nhầm [7]; Fabijan và cộng sự (2019) chỉ ra lỗi lệch tỷ lệ mẫu thường gặp "
    "[8]. Các nguyên tắc này giả định có thể chia người dùng ngẫu nhiên, điều không làm được trong một luồng live.")
w.p("**(d) Livestream commerce và dữ liệu.** Xie và cộng sự (2025) dùng dữ liệu hồi cứu để phân tích thời lượng trình bày sản "
    "phẩm [9]. Bộ dữ liệu KuaiLive (SIGIR 2026) công bố nhật ký tương tác thật của nền tảng Kuaishou [10], giúp hiệu chỉnh mô "
    "phỏng theo hành vi người xem thật.")
w.table(["Nhóm hướng", "Ưu điểm", "Hạn chế đối với bài toán livestream"], [
    ["Switchback [1]–[4]", "Có bảo đảm lý thuyết; xử lý được carryover", "Chưa kiểm chứng ở quy mô một phòng live nhỏ; chưa có công cụ cho người bán"],
    ["Hiệu chỉnh quan sát, DML [5], [6]", "Không cần can thiệp; dùng dữ liệu sẵn có", "Chệch khi nhiễu không quan sát được (độ \"nóng\" của phòng)"],
    ["Thử nghiệm A/B trực tuyến [7], [8]", "Chuẩn công nghiệp, kiểm soát báo nhầm", "Cần chia người dùng; một luồng live không chia được"],
    ["Nghiên cứu livestream [9], [10]", "Dữ liệu thật, quy mô lớn", "Quan sát hồi cứu, không có biến can thiệp ngẫu nhiên"],
], "So sánh các nhóm công trình liên quan", widths=[4, 5.2, 6.6])
w.p("**Khoảng trống nghiên cứu.** Chưa có công trình nào (i) đo trực tiếp độ lớn của lift ảo trên dashboard livestream khi "
    "người dẫn ghim theo thời điểm, (ii) so sánh có hệ thống các cách hiệu chỉnh quan sát với một thiết kế bốc thăm theo khối "
    "trên cùng bộ dữ liệu có đáp án biết trước, và (iii) đóng gói thiết kế đó thành quy trình cho người bán nhỏ. Đề tài nhắm vào "
    "ba khoảng trống này.")
w.h2("4. Mục tiêu nghiên cứu")
w.h3("4.1. Mục tiêu tổng quát")
w.p("Xác định mức độ sai lệch của số liệu dashboard livestream khi đánh giá việc ghim sản phẩm, và đề xuất một phương pháp "
    "đo kèm sản phẩm giúp người bán ra quyết định ghim dựa trên tác động nhân quả thay vì tương quan.")
w.h3("4.2. Mục tiêu cụ thể")
w.numbered([
    "MT1 – Định lượng lift ảo của dashboard khi tác động thật bằng 0, với hai kiểu người dẫn (ghim theo đám đông, ghim theo không khí bình luận). Tiêu chí: độ lệch trung bình và tỷ lệ quyết định sai trên 200 lần lặp.",
    "MT2 – Đánh giá năm cách hiệu chỉnh quan sát (chuẩn hoá theo người xem, hiệu ứng cố định, spline thời gian, spline kèm biến trễ, học máy kép). Tiêu chí: độ lệch, RMSE, tỷ lệ quyết định sai.",
    "MT3 – Kiểm định thiết kế bốc thăm theo khối 5/10/15 phút với kiểm định ngẫu nhiên hoá. Tiêu chí: tỷ lệ báo nhầm gần 5%, độ lệch gần 0, lực phát hiện ở tác động +20% và +30%.",
    "MT4 – Hiệu chỉnh tham số mô phỏng theo dữ liệu thật KuaiLive và mô tả rõ phần nào hiệu chỉnh được, phần nào không.",
    "MT5 – Trình bày sản phẩm phần mềm đã triển khai (tạo lịch bốc thăm, màn hình người dẫn, trang kết quả) và nêu rõ phần đang phát triển.",
])
w.h2("5. Đối tượng và phạm vi nghiên cứu")
w.h3("5.1. Đối tượng nghiên cứu")
w.p("Đối tượng là quyết định ghim sản phẩm trong phiên livestream bán hàng và các phương pháp đo tác động của nó: chỉ số "
    "dashboard, các ước lượng quan sát và thiết kế switchback. Người dùng kết quả là người bán và người dẫn livestream quy mô "
    "nhỏ và vừa. Dữ liệu gồm nhật ký tương tác KuaiLive (dùng để hiệu chỉnh) và dữ liệu mô phỏng có đáp án biết trước.")
w.h3("5.2. Phạm vi nghiên cứu")
w.bullets([
    "Biến kết quả chính là lượt bấm sản phẩm mỗi phút; đơn hàng và doanh thu không thuộc phạm vi phân tích chính.",
    "Kết quả định lượng là **MÔ PHỎNG** được hiệu chỉnh theo dữ liệu thật; đề tài **chưa** chạy thử nghiệm ngẫu nhiên với người bán thật.",
    "Không thuộc phạm vi: dự báo doanh thu, gợi ý sản phẩm, phân tích ngôn ngữ bình luận, và tác động lan toả giữa nhiều phòng live.",
    "Không dùng dữ liệu cá nhân; KuaiLive là dữ liệu đã ẩn danh do tác giả công bố.",
])
w.h2("6. Phương pháp nghiên cứu")
w.bullets([
    "**Nghiên cứu tài liệu:** tổng hợp công trình về switchback, suy luận nhân quả và livestream commerce.",
    "**Phân tích dữ liệu thật:** thống kê mô tả trên KuaiLive để lấy phân phối thời lượng phiên, thời gian ở lại và tốc độ bình luận.",
    "**Mô phỏng Monte Carlo có đáp án biết trước:** sinh phiên live theo mô hình hiệu chỉnh, gán chính sách ghim của người dẫn, đặt tác động thật bằng 0 (placebo) hoặc +20%, +30%.",
    "**Đánh giá phương pháp ước lượng:** so sáu cách đo quan sát và thiết kế switchback theo độ lệch, RMSE, tỷ lệ quyết định sai, tỷ lệ báo nhầm, lực phát hiện.",
    "**Thực nghiệm loại bỏ (ablation):** thay độ dài khối 5/10/15 phút; thêm/bớt biến trễ trong mô hình hiệu chỉnh.",
    "**Xây dựng sản phẩm:** đóng gói thiết kế vào ứng dụng web LiveLift của nhóm.",
])
w.h2("7. Ý nghĩa khoa học và thực tiễn")
w.p("**Ý nghĩa khoa học.** Đề tài cung cấp một khung đánh giá có đáp án biết trước cho bài toán đo tác động trong một luồng live "
    "duy nhất, chỉ ra bằng số liệu rằng hiệu chỉnh quan sát chỉ đáng tin khi yếu tố gây nhiễu quan sát được, và lượng hoá đánh "
    "đổi độ dài khối – lực phát hiện ở quy mô phòng nhỏ.")
w.p("**Ý nghĩa thực tiễn.** Người bán có một quy tắc đơn giản: không dùng chênh lệch trên dashboard để quyết định ghim; thay vào "
    "đó bốc thăm lịch trước phiên và đọc kết quả bằng khoảng tin cậy. Mức hưởng lợi thực tế chưa được đo với người bán thật, "
    "nên nhóm không khẳng định mức tăng doanh thu cụ thể.")
w.h2("8. Kế hoạch thực hiện")
w.table(["STT", "Nội dung công việc", "Thời gian", "Kết quả thực hiện"], [
    ["1", "Xây dựng dự án nền LiveLift: mô phỏng, ước lượng, ứng dụng web", "08–10/2026", "Hoàn thành (kế thừa)"],
    ["2", "Chọn đề tài, đăng ký dự thi HUIT DSC 2026", "02/12/2026", "Hoàn thành"],
    ["3", "Thiết kế thực nghiệm placebo lift ảo, cài đặt 6 phương pháp đo", "03–06/12/2026", "Hoàn thành"],
    ["4", "Chạy 200 lần lặp × 4 kịch bản quan sát và 9 cấu hình switchback", "06/12/2026", "Hoàn thành"],
    ["5", "Phân tích dữ liệu thật KuaiLive-M3 (bình luận ý định mua), Douyin", "Sau vòng loại", "Chưa hoàn thành – chuyển sang hướng phát triển"],
    ["6", "Viết báo cáo, dựng video giới thiệu", "05–06/12/2026", "Hoàn thành"],
], "Kế hoạch và tiến độ thực hiện", widths=[1.2, 7.6, 2.8, 4.2])
w.h2("9. Kết cấu báo cáo")
w.p("Ngoài phần Mở đầu và Kết luận, Phần II gồm năm chương: **Chương 1** trình bày cơ sở lý thuyết về suy luận nhân quả, các "
    "cách hiệu chỉnh quan sát và thiết kế switchback; **Chương 2** mô tả dữ liệu KuaiLive và phân tích khám phá; **Chương 3** "
    "trình bày mô hình bài toán và thiết kế thực nghiệm; **Chương 4** báo cáo kết quả, diễn giải và thảo luận; **Chương 5** mô tả "
    "sản phẩm phần mềm đã triển khai.")

# ================================================================== PHẦN II
w.page_break()
w.h1("PHẦN II: NỘI DUNG")
w.h2("CHƯƠNG 1: CƠ SỞ LÝ THUYẾT")
w.h3("1.1. Khung kết quả tiềm năng và tác động của việc ghim")
w.p("Xét một phiên live chia thành các phút t = 1, …, T. Gọi D_t ∈ {0, 1} là trạng thái ghim sản phẩm, Y_t là số lượt bấm. "
    "Theo khung kết quả tiềm năng, mỗi phút có hai kết quả Y_t(1) và Y_t(0); tác động cần đo là tỷ lệ tăng trung bình:")
w.eq("τ = E[Y_t(1)] / E[Y_t(0)] − 1", "1.1")
w.p("Dashboard tính chênh lệch quan sát giữa phút ghim và không ghim:")
w.eq("τ̂_dash = Ȳ(D = 1) / Ȳ(D = 0) − 1", "1.2")
w.p("τ̂_dash chỉ bằng τ khi việc ghim độc lập với kết quả tiềm năng, tức D_t ⟂ (Y_t(0), Y_t(1)). Khi người dẫn ghim lúc phòng "
    "đông hoặc sôi nổi, giả định này bị vi phạm: E[Y_t(0) | D_t = 1] > E[Y_t(0) | D_t = 0], và phần chênh lệch đó chính là "
    "**lift ảo**.")
w.h3("1.2. Các cách hiệu chỉnh quan sát")
w.p("**Chuẩn hoá theo người xem.** Nếu lượt bấm tỷ lệ với số người xem V_t, chia cho V_t loại được nhiễu do lưu lượng. "
    "**Mô hình Poisson log-tuyến tính** với offset log V_t:")
w.eq("log E[Y_t] = log V_t + α + g(t) + β·X_t + θ·D_t,   τ̂ = e^θ − 1", "1.3")
w.p("trong đó g(t) là hiệu ứng cố định theo pha 15 phút (FE) hoặc hàm spline bậc ba của thời gian trong phiên, X_t là biến "
    "trễ (bình luận, người xem ở các phút trước). **Học máy kép** (DML) theo mô hình tuyến tính một phần Y_t/V_t = θ·D_t + "
    "m(X_t) + ε, ước lượng hai hàm phụ m(X) = E[Y/V | X] và e(X) = E[D | X] bằng mô hình cây với cross-fitting 5 phần, rồi lấy:")
w.eq("θ̂ = Σ (D_t − ê(X_t))·(Y_t/V_t − m̂(X_t)) / Σ (D_t − ê(X_t))²", "1.4")
w.p("DML khử chệch do điều chỉnh sai mô hình nhưng vẫn cần giả định **không có nhiễu không quan sát** [5].")
w.h3("1.3. Thiết kế switchback và kiểm định ngẫu nhiên hoá")
w.p("Switchback chia phiên thành các khối dài b phút; trước phiên, mỗi khối được bốc thăm vào trạng thái BẬT (ghim) hoặc TẮT, "
    "cân bằng 50/50 và niêm phong lịch [1]. Vì phép gán độc lập với mọi yếu tố của phòng, so sánh giữa khối BẬT và TẮT ước lượng "
    "không chệch τ. Thống kê kiểm định là log tỷ số tỷ lệ bấm trên người xem giữa hai nhánh. Phân phối của thống kê dưới H0 "
    "(không có tác động) được lấy bằng cách **bốc thăm lại** lịch theo đúng cơ chế gán (kiểm định ngẫu nhiên hoá Fisher), nên "
    "p-value chính xác mà không cần giả định phân phối [3]. Burn-in bỏ phút đầu mỗi khối để giảm ảnh hưởng của khối trước [2].")
w.code([
    "Thuật toán 1 – Phân tích switchback bằng kiểm định ngẫu nhiên hoá",
    "Vào : lượt bấm C, người xem V theo phút; lịch gán a[khối]; số lần bốc lại B",
    "1. Bỏ burn-in: giữ các phút có (t mod b) ≥ 1",
    "2. S_obs ← log[(ΣC/ΣV | a=1) / (ΣC/ΣV | a=0)]",
    "3. for k = 1..B: a* ← hoán vị cân bằng của a trong từng phiên; S_k ← S(a*)",
    "4. p ← (1 + #{|S_k| ≥ |S_obs|}) / (B + 1);  τ̂ ← exp(S_obs) − 1",
    "Ra : τ̂, p  →  ĐỔI nếu p < 0,05 và τ̂ > 0; GIỮ nếu KTC loại trừ mức tăng đáng kể; còn lại ĐO THÊM",
])
w.h3("1.4. Thực nghiệm placebo và đánh giá bằng mô phỏng")
w.p("Trong dữ liệu thật không biết tác động đúng nên không thể đo độ lệch của một phương pháp. Thực nghiệm placebo giải quyết "
    "bằng cách đặt tác động thật bằng 0: khi đó mọi \"lift\" ước lượng được là sai lệch. Kết hợp với mô phỏng Monte Carlo có tham "
    "số hiệu chỉnh theo dữ liệu thật, ta đo được độ lệch, RMSE, tỷ lệ báo nhầm và lực phát hiện của từng phương pháp.")
w.h3("KẾT CHƯƠNG 1")
w.p("Chương 1 chỉ ra rằng chênh lệch trên dashboard chỉ là tác động nhân quả khi việc ghim độc lập với trạng thái phòng; các "
    "phương pháp hiệu chỉnh quan sát cần giả định mọi nhiễu đều quan sát được, còn switchback có bảo đảm không chệch nhờ bốc thăm. "
    "Các chương sau kiểm tra những nhận định này bằng số liệu.")

# ------------------------------------------------------------------ CHƯƠNG 2
w.page_break()
w.h2("CHƯƠNG 2: DỮ LIỆU VÀ PHÂN TÍCH KHÁM PHÁ")
w.h3("2.1. Nguồn dữ liệu")
w.table(["Bộ dữ liệu", "Nguồn, giấy phép", "Quy mô", "Vai trò trong đề tài"], [
    ["KuaiLive", "Kuaishou, SIGIR 2026; Zenodo 16565801; arXiv:2508.05633 [10]", "21 ngày nhật ký; 1.157.314 phòng shop; 445.575 lượt vào có thời gian xem", "Hiệu chỉnh mô phỏng (thời lượng phiên, thời gian ở lại, tốc độ bình luận)"],
    ["Dữ liệu mô phỏng", "Sinh bởi mã nguồn của nhóm (lift_ao_sim.py), seed 20261206", "4 kịch bản quan sát × 200 lần lặp × 3 phiên × 120 phút; 9 cấu hình switchback × 200 lần lặp", "Có đáp án biết trước để đo độ lệch, báo nhầm, lực"],
    ["KuaiLive-M3, Douyin product-pitch", "arXiv:2607.24862; Mendeley Data", "8,28 triệu bình luận; 9.641 lượt giới thiệu", "Đã đăng ký; **chưa sử dụng** ở vòng này"],
], "Nguồn dữ liệu sử dụng", widths=[3, 4.6, 4.4, 3.8])
w.h3("2.2. Tiền xử lý dữ liệu KuaiLive")
w.p("Từ tệp room.csv, nhóm lọc các phòng thuộc loại bán hàng (shop); nối với nhật ký vào phòng để tính thời gian ở lại của từng "
    "lượt vào và thời lượng phiên; đếm bình luận và lượt thích trong phòng shop. Dữ liệu được đọc theo khối 2 triệu dòng để xử lý "
    "trên máy cá nhân. Mã định danh người dùng đã được tác giả bộ dữ liệu ẩn danh; nhóm không lưu thêm thông tin cá nhân. Toàn bộ "
    "quy trình nằm trong analysis/calibration/kuailive_calibration.py của kho mã nguồn.")
w.h3("2.3. Phân tích khám phá")
F["kl"] = w.figure(H / "h-kuailive.png", "Phân phối thời gian ở lại và thời lượng phiên shop trên KuaiLive", 15.5,
                   "nhóm tính từ KuaiLive [10]")
w.p("Thời gian ở lại có phân phối **lệch phải cực mạnh**: trung vị chỉ 0,09 phút (khoảng 5 giây) nhưng trung bình 2,04 phút – "
    "người dùng lướt phòng live như lướt video ngắn. Riêng nhóm người xem gắn bó (ở lại trên 1 phút, chiếm 19% số lượt vào) có trung "
    "vị 3,6 phút và trung bình 10 phút. Phiên shop có trung vị 134 phút. Tốc độ bình luận đo được là 0,016 bình luận trên mỗi người "
    "xem mỗi phút, thấp hơn khoảng 15 lần so với tham số giả định ban đầu của mô phỏng (0,25).")
w.table(["Tham số mô phỏng", "Giá trị dùng", "Căn cứ"], [
    ["Thời lượng phiên", "120 phút", "Trung vị phiên shop KuaiLive 134 phút (làm tròn xuống)"],
    ["Tốc độ bình luận", "0,016 / người xem·phút", "Đo trực tiếp trên KuaiLive"],
    ["Người xem đồng thời nền", "59", "Điểm tham chiếu MDE của dự án LiveLift"],
    ["Tỷ lệ bấm sản phẩm", "0,02 / người xem·phút", "**Giả định** – KuaiLive không có biến bấm sản phẩm ghim"],
    ["Động học người xem, độ \"nóng\"", "AR(1): φ = 0,9 và 0,85", "Giả định để tạo dao động trong phiên"],
], "Hiệu chỉnh tham số mô phỏng theo dữ liệu thật", widths=[4.6, 4, 7.2])
w.p("**Giới hạn của dữ liệu.** KuaiLive ghi \"click\" là *vào phòng*, không phải bấm vào sản phẩm được ghim, và không có biến can "
    "thiệp nào; vì vậy dữ liệu thật chỉ dùng để hiệu chỉnh *hình dạng* hành vi người xem, không dùng để kết luận về tác động của việc ghim.")
w.h3("KẾT CHƯƠNG 2")
w.p("Dữ liệu thật cho thấy lưu lượng phòng live dao động mạnh và tập trung vào nhóm người xem gắn bó, đúng loại môi trường mà "
    "thời điểm ghim có thể tạo ra lift ảo lớn. Các tham số đo được dùng để hiệu chỉnh mô phỏng ở Chương 3; tham số không đo được "
    "được ghi rõ là giả định.")

# ------------------------------------------------------------------ CHƯƠNG 3
w.page_break()
w.h2("CHƯƠNG 3: MÔ HÌNH VÀ PHƯƠNG PHÁP NGHIÊN CỨU")
w.h3("3.1. Phát biểu bài toán")
w.p("**Đầu vào:** chuỗi theo phút của một hoặc nhiều phiên live gồm số người xem V_t, số bình luận K_t, trạng thái ghim D_t, "
    "lượt bấm Y_t. **Đầu ra:** ước lượng τ̂ của tác động ghim, khoảng tin cậy hoặc p-value, và quyết định ĐỔI / GIỮ / ĐO THÊM. "
    "**Giả thiết:** không có tác động lan sang phiên khác; hiệu ứng kéo dài trong khối được xử lý bằng burn-in. **Ràng buộc:** "
    "một luồng phát duy nhất, quy mô vài chục người xem đồng thời, chỉ vài phiên mỗi tuần.")
F["qt"] = w.figure(H / "h-quy-trinh.png", "Quy trình nghiên cứu", 16)
w.h3("3.2. Mô hình sinh dữ liệu")
w.p("Mỗi phút t của một phiên 120 phút được sinh như sau:")
w.eq("log V_t = log V₀ + 0,5·sin(πt/T) − 0,25 + u_t,   u_t = 0,9·u_{t−1} + ε_t,  ε_t ~ N(0; 0,12²)", "3.1")
w.eq("h_t = 0,85·h_{t−1} + η_t,  η_t ~ N(0; 0,22²)   (độ \"nóng\" của phòng, KHÔNG quan sát được)", "3.2")
w.eq("K_t ~ Poisson(0,016·V_t·e^{h_t}),     Y_t ~ Poisson(0,02·V_t·e^{h_t}·(1 + τ·D_t))", "3.3")
w.p("Biến ẩn h_t đại diện cho những khoảnh khắc người dẫn chốt deal, tặng quà, hoặc nội dung cuốn hút – làm tăng cả bình luận "
    "lẫn lượt bấm nhưng hệ thống không ghi lại trực tiếp. Bình luận K_t là một tín hiệu nhiễu của h_t.")
F["ph"] = w.figure(H / "h-phien-minh-hoa.png", "Một phiên mô phỏng minh hoạ: người dẫn kiểu H2 ghim trùng lúc phòng \"nóng\"", 15.5,
                   "mô phỏng của nhóm, seed 7")
w.h3("3.3. Hai kiểu người dẫn (chính sách ghim quan sát)")
w.bullets([
    "**H1 – ghim theo đám đông:** ghim khi số người xem phút trước vượt 1,1 lần trung vị 15 phút gần nhất. Yếu tố gây nhiễu (V_t) **quan sát được**.",
    "**H2 – ghim theo không khí:** ghim khi bình luận 3 phút gần nhất vượt 1,05 lần trung bình 15 phút trước. Vì bình luận phản ánh h_t, việc ghim trùng lúc phòng \"nóng\" – yếu tố gây nhiễu **không quan sát được** trực tiếp.",
    "Mỗi lần ghim kéo dài tối thiểu 3 phút; 15 phút đầu phiên không ghim. Tỷ lệ thời gian ghim thu được: 36% (H1) và 46% (H2).",
])
w.h3("3.4. Sáu phương pháp đo và thiết kế đề xuất")
w.table(["Ký hiệu", "Phương pháp", "Biến kiểm soát", "Cài đặt"], [
    ["M0", "Dashboard", "Không", "Tỷ số lượt bấm/phút giữa phút ghim và không ghim"],
    ["M1", "Chuẩn hoá theo người xem", "V_t", "Tỷ số ΣY/ΣV giữa hai nhóm phút"],
    ["M2", "Hiệu ứng cố định pha", "Pha 15 phút × phiên", "GLM Poisson, offset log V"],
    ["M3", "Spline thời gian", "B-spline bậc 3 (8 bậc tự do) + phiên", "GLM Poisson, offset log V"],
    ["M4", "Spline + biến trễ", "M3 + log bình luận trễ 1–3 phút, log người xem trễ 1 phút", "GLM Poisson, offset log V"],
    ["M5", "Học máy kép (DML)", "t, log V, bình luận và người xem trễ 1–3 phút", "Extra-Trees, cross-fitting 5 phần"],
    ["SB", "Switchback (đề xuất)", "Bốc thăm, không cần kiểm soát", "Khối 5/10/15 phút, cân bằng, burn-in 1 phút, 400 lần bốc lại"],
], "Các phương pháp được so sánh", widths=[1.4, 3.6, 5.2, 5.6])
w.h3("3.5. Thiết kế thực nghiệm và tiêu chí đánh giá")
w.p("Mỗi lần lặp gồm 3 phiên × 120 phút. Thực nghiệm quan sát chạy 2 kiểu người dẫn × 2 mức tác động (τ = 0 là placebo; τ = 0,3) "
    "× 200 lần lặp (DML: 100 lần lặp do chi phí tính toán). Thực nghiệm switchback chạy 3 độ dài khối × 3 mức tác động (0; 0,2; 0,3) × "
    "200 lần lặp. Toàn bộ dùng hạt giống ngẫu nhiên cố định 20261206 để chạy lại cho kết quả trùng khớp.")
w.bullets([
    "**Độ lệch** = trung bình(τ̂) − τ;  **RMSE** = √trung bình(τ̂ − τ)².",
    "**Tỷ lệ quyết định sai:** khi τ = 0, tỷ lệ lần lặp mà τ̂ > +10% (người bán sẽ kết luận \"ghim có hiệu quả\" – ngưỡng gắn với chi phí: tiếp tục chiếm sóng cho sản phẩm không hiệu quả). Khi τ = 0,3: tỷ lệ τ̂ ≤ +10% (bỏ lỡ chiến lược tốt).",
    "**Tỷ lệ báo nhầm (FPR):** tỷ lệ p < 0,05 khi τ = 0, kèm KTC 95% nhị thức; **lực phát hiện:** tỷ lệ p < 0,05 khi τ > 0.",
])
w.p("**Điểm khác biệt so với cách làm hiện có:** (i) dùng placebo có đáp án biết trước thay vì tin vào một mô hình hiệu chỉnh; "
    "(ii) tách bạch nhiễu quan sát được (H1) và không quan sát được (H2) để chỉ ra điều kiện hiệu chỉnh thất bại; (iii) đánh giá "
    "switchback ở quy mô một phòng nhỏ và quy về quyết định có chi phí cho người bán.")
w.h3("KẾT CHƯƠNG 3")
w.p("Chương 3 xây dựng một môi trường thử nghiệm có đáp án biết trước, hai kiểu người dẫn đại diện hai loại nhiễu, sáu phương "
    "pháp đo quan sát và thiết kế switchback, cùng tiêu chí đánh giá gắn với quyết định của người bán.")

# ------------------------------------------------------------------ CHƯƠNG 4
w.page_break()
w.h2("CHƯƠNG 4: THỰC NGHIỆM VÀ THẢO LUẬN")
w.h3("4.1. Môi trường thực nghiệm")
w.p("Python 3 với numpy, pandas, statsmodels 0.15 (GLM Poisson), patsy (B-spline), scikit-learn 1.8 (Extra-Trees, KFold), "
    "matplotlib; chạy trên máy cá nhân 12 luồng, tổng thời gian khoảng 4 phút. Lệnh chạy lại: "
    "python lift_ao_sim.py --reps 200 --dml-reps 100 rồi python ve_hinh.py (thư mục thuc-nghiem).")
w.h3("4.2. Kết quả thực nghiệm placebo (MÔ PHỎNG, tác động thật = 0)")
rows = []
for m, nm in [("M0", "Dashboard"), ("M1", "Chuẩn hoá người xem"), ("M2", "FE pha 15 phút"), ("M3", "Spline thời gian"),
              ("M4", "Spline + biến trễ"), ("M5", "Học máy kép")]:
    rows.append([nm, pc(O("H1", 0, m)), pc(O("H1", 0, m, "rmse"), False), pc(O("H1", 0, m, "wrong_decision"), False, 0),
                 pc(O("H2", 0, m)), pc(O("H2", 0, m, "rmse"), False), pc(O("H2", 0, m, "wrong_decision"), False, 0)])
w.table(["Phương pháp", "H1: lift ước lượng", "H1: RMSE", "H1: % quyết định sai", "H2: lift ước lượng", "H2: RMSE", "H2: % quyết định sai"],
        rows, "Lift ước lượng khi tác động thật bằng 0 (200 lần lặp; DML 100 lần lặp)", widths=[3.6, 2.2, 1.8, 2.2, 2.2, 1.8, 2.2],
        font=10.5, source="kết quả mô phỏng của nhóm, thuc-nghiem/ket-qua/quan-sat-tong-hop.csv")
F["la"] = w.figure(H / "h-lift-ao.png", "Lift ảo của từng phương pháp khi tác động thật bằng 0 (thanh sai số: ±1 độ lệch chuẩn)", 16)
w.p(f"**Dashboard báo lift ảo lớn ở cả hai kiểu người dẫn:** {pc(O('H1', 0, 'M0'))} với H1 và {pc(O('H2', 0, 'M0'))} với H2, dù "
    f"việc ghim không có tác dụng gì. Với ngưỡng +10%, người bán sẽ kết luận sai \"ghim có hiệu quả\" ở "
    f"{pc(O('H1', 0, 'M0', 'wrong_decision'), False, 1)} (H1) và {pc(O('H2', 0, 'M0', 'wrong_decision'), False, 1)} (H2) số lần lặp.")
w.p(f"**Khi nhiễu quan sát được (H1)**, chỉ cần chuẩn hoá theo số người xem đã khử gần hết sai lệch ({pc(O('H1', 0, 'M1'))}); "
    f"FE, spline và DML cho kết quả tương tự ({pc(O('H1', 0, 'M5'))} đến {pc(O('H1', 0, 'M3'))}). Tuy vậy, tỷ lệ quyết định sai "
    f"vẫn còn {pc(O('H1', 0, 'M5', 'wrong_decision'), False, 0)}–{pc(O('H1', 0, 'M4', 'wrong_decision'), False, 0)} vì với 3 phiên, "
    f"độ dao động của ước lượng (RMSE khoảng {pc(O('H1', 0, 'M1', 'rmse'), False, 0)}) vẫn lớn: một ước lượng điểm không kèm khoảng tin "
    "cậy không đủ để ra quyết định.")
w.p(f"**Khi nhiễu không quan sát được (H2)**, các phương pháp hiệu chỉnh thông dụng thất bại: chuẩn hoá người xem còn "
    f"{pc(O('H2', 0, 'M1'))}, FE pha {pc(O('H2', 0, 'M2'))}, spline {pc(O('H2', 0, 'M3'))}. Thêm biến trễ bình luận – một tín hiệu "
    f"gián tiếp của độ \"nóng\" – giảm mạnh sai lệch (M4: {pc(O('H2', 0, 'M4'))}; DML: {pc(O('H2', 0, 'M5'))}) nhưng **không đưa về 0**, "
    f"và vẫn có {pc(O('H2', 0, 'M4', 'wrong_decision'), False, 0)}–{pc(O('H2', 0, 'M5', 'wrong_decision'), False, 0)} số lần dẫn tới quyết "
    "định sai. Điều này đúng như lý thuyết ở Chương 1: DML chỉ khử chệch khi mọi nhiễu nằm trong tập biến kiểm soát.")
F["qd"] = w.figure(H / "h-quyet-dinh-sai.png", "Tỷ lệ lần lặp dẫn tới quyết định sai \"ghim có hiệu quả\" (tác động thật = 0)", 14.5)
w.h3("4.3. Kết quả khi có tác động thật (τ = +30%)")
w.p(f"Khi tác động thật là +30%, dashboard thổi phồng thành {pc(O('H1', .3, 'M0'))} (H1) và {pc(O('H2', .3, 'M0'))} (H2). "
    f"Với H2, FE và spline vẫn chệch lên (+{O('H2', .3, 'M2', 'bias') * 100:.1f}".replace(".", ",") +
    f" đến +{O('H2', .3, 'M3', 'bias') * 100:.1f} điểm phần trăm)".replace(".", ",") +
    f"; DML cho {pc(O('H2', .3, 'M5'))}. Như vậy sai lệch không chỉ xuất hiện khi không có tác động mà còn làm phóng đại tác động có thật, "
    "khiến người bán đánh giá quá cao giá trị của chiến lược ghim.")
w.h3("4.4. Kết quả thiết kế switchback và thực nghiệm loại bỏ độ dài khối")
rows = []
for b in (5, 10, 15):
    rows.append([f"{b} phút", f"{SB(b, 0, 'reject_rate') * 100:.1f}% [{SB(b, 0, 'reject_ci_lo') * 100:.1f}; {SB(b, 0, 'reject_ci_hi') * 100:.1f}]".replace(".", ","),
                 pc(SB(b, 0, "bias")), pc(SB(b, .2, "reject_rate"), False), pc(SB(b, .3, "reject_rate"), False), pc(SB(b, .3, "bias"))])
w.table(["Độ dài khối", "Báo nhầm khi τ = 0 [KTC 95%]", "Độ lệch khi τ = 0", "Lực khi τ = +20%", "Lực khi τ = +30%", "Độ lệch khi τ = +30%"],
        rows, "Switchback với kiểm định ngẫu nhiên hoá (3 phiên × 120 phút, 200 lần lặp, kịch bản có nhiễu ẩn)",
        widths=[2.2, 4, 2.4, 2.4, 2.4, 2.4], font=10.5, source="thuc-nghiem/ket-qua/switchback-tong-hop.csv")
F["sb"] = w.figure(H / "h-switchback.png", "Tỷ lệ bác bỏ H0 của switchback theo độ dài khối và tác động thật", 13)
w.p(f"Thiết kế bốc thăm giữ tỷ lệ báo nhầm sát mức danh nghĩa: {SB(5, 0, 'reject_rate') * 100:.1f}% với khối 5 phút".replace(".", ",") +
    f", {SB(10, 0, 'reject_rate') * 100:.1f}% với khối 10 phút".replace(".", ",") +
    " – các khoảng tin cậy đều chứa 5% – và độ lệch gần 0 ở mọi cấu hình, **kể cả khi tồn tại nhiễu ẩn h_t** làm các phương pháp "
    "quan sát thất bại. Đây là ưu điểm cốt lõi: bốc thăm cắt đứt liên hệ giữa thời điểm ghim và trạng thái phòng.")
w.p(f"Thực nghiệm loại bỏ cho thấy khối ngắn hơn cho lực phát hiện cao hơn: ở τ = +30%, lực đạt {pc(SB(5, .3, 'reject_rate'), False)} "
    f"(5 phút), {pc(SB(10, .3, 'reject_rate'), False)} (10 phút) và {pc(SB(15, .3, 'reject_rate'), False)} (15 phút), do khối ngắn tạo "
    "nhiều cặp so sánh hơn và trung bình hoá tốt hơn dao động của độ \"nóng\". Khối 5 phút vì vậy được chọn làm mặc định, với burn-in "
    "1 phút để hạn chế hiệu ứng kéo dài.")
w.h3("4.5. Đối chiếu với kết quả kiểm định trước đó của dự án LiveLift")
w.p("Trong dự án nền LiveLift, nhóm đã kiểm định cùng đường phân tích trên một bộ mô phỏng chi tiết hơn (LiveRoomSim: người xem "
    "lướt qua, nền tảng đẩy thêm người khi phòng nóng, dư âm sau khi gỡ ghim, đơn hàng đến trễ), 40 ô × 200 lần lặp × 3 phiên × 120 "
    "phút. Kết quả: báo nhầm trung bình 4,3% trên 12 ô lượt nhấp (khối 5 phút: 4,5–6%); lực 95% ở tác động +30% với khối 5 phút và "
    "63% với khối 10 phút; dư âm nửa đời 300 giây làm ước lượng lệch về phía 0 (−46% khi không bỏ đầu khối, −35% khi bỏ 180 giây), "
    "tức thiên về bảo thủ. Hai bộ mô phỏng khác nhau nhưng cùng kết luận: switchback kiểm soát được báo nhầm, khối 5 phút có lực cao hơn "
    "khối 10 phút. Lực trong thực nghiệm của đề tài thấp hơn (56%) vì đề tài cố ý đưa vào nhiễu ẩn h_t có phương sai lớn.")
w.h3("4.6. Thảo luận: ưu điểm, hạn chế và các trường hợp chưa đạt")
w.bullets([
    "**Ưu điểm:** kết luận dựa trên đáp án biết trước; hai kiểu người dẫn cho thấy rõ điều kiện để hiệu chỉnh quan sát đáng tin; switchback không chệch trong mọi kịch bản đã thử.",
    f"**Trường hợp chưa đạt 1 – lực phát hiện thấp:** với 3 phiên, tác động +20% chỉ phát hiện được {pc(SB(5, .2, 'reject_rate'), False)} số lần. Người bán cần nhiều phiên hơn hoặc chấp nhận kết luận ĐO THÊM; đây là lý do sản phẩm có trạng thái ĐO THÊM thay vì ép ra kết luận.",
    "**Trường hợp chưa đạt 2 – DML vẫn chệch khi có nhiễu ẩn**, dù đã dùng biến trễ bình luận; nhóm chưa thử các biến đại diện tốt hơn (nội dung bình luận, tín hiệu âm thanh).",
    "**Giới hạn giả định:** tỷ lệ bấm nền 0,02 và cấu trúc AR(1) là giả định; chưa mô hình hiệu ứng kéo dài trong thực nghiệm mới (đã có trong LiveRoomSim).",
    "**Chưa có dữ liệu can thiệp thật:** mọi kết quả về tác động là MÔ PHỎNG; nhóm chưa chạy phiên thử nghiệm ngẫu nhiên nào với người bán.",
])
w.h3("KẾT CHƯƠNG 4")
w.p(f"Dashboard tạo lift ảo {pc(O('H1', 0, 'M0'))} đến {pc(O('H2', 0, 'M0'))} khi tác động thật bằng 0. Hiệu chỉnh quan sát chỉ sửa được "
    "khi nhiễu quan sát được; khi nhiễu ẩn, sai lệch còn đến hơn 20% với FE/spline và khoảng 6–7% với DML. Switchback giữ báo nhầm quanh "
    "5–6% và không chệch, đổi lại cần đủ số phiên để có lực.")

# ------------------------------------------------------------------ CHƯƠNG 5
w.page_break()
w.h2("CHƯƠNG 5: THIẾT KẾ VÀ XÂY DỰNG SẢN PHẨM")
w.h3("5.1. Yêu cầu")
w.p("**Chức năng:** (1) tạo phiên live và danh mục sản phẩm; (2) bốc thăm lịch BẬT/TẮT theo khối *trước* khi lên sóng và lưu hạt "
    "giống để kiểm chứng; (3) màn hình người dẫn không hiển thị lịch để hạn chế người dẫn thay đổi hành vi theo nhánh; (4) ghi nhận sự kiện "
    "trong phiên; (5) phân tích bằng kiểm định ngẫu nhiên hoá, báo tác động kèm KTC 95% và kết luận ĐỔI / GIỮ / ĐO THÊM; (6) ước tính MDE "
    "theo số phiên. **Phi chức năng:** tái lập được (cùng hạt giống cho cùng lịch), dữ liệu bền vững qua khởi động lại, kiểm thử tự động.")
w.h3("5.2. Kiến trúc và công nghệ")
w.p("Lõi phân tích và mô phỏng viết bằng Python (gói livelift: các mô-đun sim, analysis, nlp); API bằng FastAPI; lưu trữ PostgreSQL; "
    "giao diện web Next.js; triển khai bằng Docker Compose với Caddy làm reverse proxy. Luồng xử lý: người bán tạo phiên → API bốc thăm "
    "lịch và lưu hạt giống → trong phiên, bảng điều khiển gửi lệnh ghim theo lịch, màn hình người dẫn chỉ nhận thông tin sản phẩm → sau "
    "phiên, mô-đun phân tích chạy kiểm định ngẫu nhiên hoá và trả kết quả về trang Kết quả.")
w.h3("5.3. Giao diện đã triển khai")
F["sp1"] = w.figure(H / "l3-05-buoc3-lich-da-boc.png", "Bốc thăm lịch BẬT/TẮT trước khi lên sóng (16 khối, ghi lại hạt giống)", 12.5,
                    "ảnh chụp ứng dụng LiveLift của nhóm, dữ liệu minh hoạ")
F["sp2"] = w.figure(H / "l4-01-ket-qua.png", "Trang Kết quả: tác động ước lượng, KTC 95%, p-value và bảng MDE", 14,
                    "ảnh chụp ứng dụng LiveLift của nhóm, dữ liệu mô phỏng")
w.p("Trang Kết quả trình bày đúng logic ra quyết định: trong ví dụ ở Hình trên, KTC 95% còn chứa 0 nên hệ thống báo \"chưa kết luận "
    "được\" và chỉ ra cần thêm bao nhiêu phiên (MDE) thay vì đưa ra một con số lift dễ gây hiểu lầm.")
w.h3("5.4. Kiểm thử")
w.p("Kho mã có bộ kiểm thử tự động pytest. Lần chạy đầy đủ gần nhất được ghi nhận (27/09/2026): 2.087 test nhanh đạt, 17/17 cổng chậm "
    "(mô phỏng/thống kê, đánh giá NLP, build giao diện) và 10/10 test trình duyệt – tổng 2.114 đạt, 2 bỏ qua, 0 lỗi. Hiệu chuẩn A/A của bộ "
    "ước lượng: bác bỏ 3,50% (7/200) ở mức danh nghĩa 5%. Mã thực nghiệm mới của đề tài (lift_ao_sim.py) được kiểm tra bằng chạy thử nhỏ và "
    "chạy đầy đủ với hạt giống cố định.")
w.h3("5.5. Phần đã triển khai và phần dự kiến")
w.table(["Thành phần", "Trạng thái"], [
    ["Tạo phiên, bốc thăm lịch, màn hình người dẫn, trang kết quả, bảng MDE", "Đã triển khai (ứng dụng LiveLift)"],
    ["Mô-đun mô phỏng và thực nghiệm placebo lift ảo (lift_ao_sim.py)", "Đã triển khai (mã nguồn, chạy dòng lệnh)"],
    ["Màn hình \"Kiểm tra lift ảo\": người bán tải log phiên, hệ thống ước tính phần lift có thể do thời điểm ghim", "**Dự kiến** – chưa tích hợp giao diện"],
    ["Kết nối dữ liệu thật từ nền tảng (TikTok Shop, Facebook Live)", "**Dự kiến**"],
], "Đối chiếu phần đã triển khai và phần dự kiến của sản phẩm", widths=[11, 4.8])
w.h3("KẾT CHƯƠNG 5")
w.p("Sản phẩm hiện thực hoá thiết kế switchback thành quy trình bốn bước cho người bán, trình bày kết quả bằng khoảng tin cậy và kết "
    "luận có trạng thái ĐO THÊM. Màn hình kiểm tra lift ảo trên dữ liệu của người bán là hướng phát triển tiếp theo.")

# ================================================================== PHẦN III
w.page_break()
w.h1("PHẦN III: KẾT LUẬN")
w.h2("1. Tổng kết kết quả nghiên cứu")
w.table(["Mục tiêu", "Kết quả", "Mức độ"], [
    ["MT1 – Định lượng lift ảo", f"Dashboard báo {pc(O('H1', 0, 'M0'))} (H1) và {pc(O('H2', 0, 'M0'))} (H2) khi tác động thật = 0; quyết định sai {pc(O('H1', 0, 'M0', 'wrong_decision'), False, 0)} và {pc(O('H2', 0, 'M0', 'wrong_decision'), False, 0)}", "Hoàn thành (mô phỏng)"],
    ["MT2 – Đánh giá 5 cách hiệu chỉnh", "Sửa được khi nhiễu quan sát được; thất bại khi nhiễu ẩn (FE/spline còn +22% đến +27%, DML +6,9%)", "Hoàn thành (mô phỏng)"],
    ["MT3 – Kiểm định switchback", f"Báo nhầm {SB(5, 0, 'reject_rate') * 100:.1f}% (khối 5 phút), độ lệch ≈ 0; lực {pc(SB(5, .3, 'reject_rate'), False)} ở +30% với 3 phiên".replace(".", ","), "Hoàn thành (mô phỏng)"],
    ["MT4 – Hiệu chỉnh theo dữ liệu thật", "Thời lượng phiên, thời gian ở lại, tốc độ bình luận từ KuaiLive; tỷ lệ bấm còn là giả định", "Hoàn thành một phần"],
    ["MT5 – Sản phẩm", "Ứng dụng LiveLift: bốc thăm lịch, màn hình người dẫn, trang kết quả; màn hình kiểm tra lift ảo chưa tích hợp", "Hoàn thành một phần"],
], "Đối chiếu kết quả với mục tiêu nghiên cứu", widths=[4, 8.6, 3.2])
w.h2("2. Các đóng góp chính của đề tài")
w.p("**Phần nhóm tự thực hiện mới trong đề tài này:** (1) thiết kế thực nghiệm placebo đo lift ảo với hai loại nhiễu (quan sát được và "
    "ẩn); (2) đánh giá có hệ thống sáu phương pháp đo trên cùng đáp án biết trước, quy về tỷ lệ quyết định sai cho người bán; (3) thực "
    "nghiệm loại bỏ độ dài khối switchback ở quy mô phòng nhỏ; (4) mã nguồn tái lập được toàn bộ số liệu. **Kế thừa từ dự án LiveLift của "
    "nhóm:** ứng dụng web, bộ mô phỏng LiveRoomSim và kết quả kiểm định trước đó. **Phương pháp đã có của tác giả khác:** thiết kế switchback "
    "và kiểm định ngẫu nhiên hoá [1]–[3], học máy kép [5].")
w.h2("3. Hạn chế của đề tài")
w.bullets([
    "Kết quả về tác động là **mô phỏng**; chưa có phiên thử nghiệm ngẫu nhiên với người bán thật, nên chưa đo được lợi ích kinh tế.",
    "Tỷ lệ bấm sản phẩm và cấu trúc động học (AR(1)) là giả định; KuaiLive không có biến bấm sản phẩm ghim.",
    "Dữ liệu KuaiLive-M3 và Douyin đã đăng ký nhưng chưa được phân tích ở vòng này.",
    "Với 3 phiên, lực phát hiện tác động +30% chỉ khoảng 56%; cần nhiều phiên hơn cho kết luận chắc chắn.",
    "Màn hình kiểm tra lift ảo cho người bán chưa được tích hợp vào giao diện.",
])
w.h2("4. Hướng phát triển trong tương lai")
w.bullets([
    "Chạy thử nghiệm switchback thật với 2–3 người bán đối tác để đo tác động và kiểm chứng mô phỏng.",
    "Phân tích bình luận ý định mua trên KuaiLive-M3 để xây biến đại diện cho độ \"nóng\" của phòng, giảm chệch của hiệu chỉnh quan sát.",
    "Tích hợp màn hình \"Kiểm tra lift ảo\" và kết nối dữ liệu từ TikTok Shop / Facebook Live.",
    "Mở rộng sang biến kết quả đơn hàng, doanh thu và mô hình hiệu ứng kéo dài trong thực nghiệm mới.",
])

# ================================================================== TÀI LIỆU THAM KHẢO
w.page_break()
w.h1("TÀI LIỆU THAM KHẢO")
refs = [
    "I. Bojinov, D. Simchi-Levi, and J. Zhao, \"Design and analysis of switchback experiments,\" *Management Science*, vol. 69, no. 7, 2023.",
    "Y. Hu and S. Wager, \"Switchback experiments under geometric mixing,\" arXiv:2209.00197, 2022.",
    "I. Bojinov and N. Shephard, \"Time series experiments and causal estimands: Exact randomization tests and trading,\" *Journal of the American Statistical Association*, vol. 114, no. 528, 2019.",
    "R. Xiong, A. Chin, and S. Taylor, \"Data-driven switchback experiments,\" arXiv:2406.06768, 2024.",
    "V. Chernozhukov, D. Chetverikov, M. Demirer, E. Duflo, C. Hansen, W. Newey, and J. Robins, \"Double/debiased machine learning for treatment and structural parameters,\" *The Econometrics Journal*, vol. 21, no. 1, pp. C1–C68, 2018.",
    "W. Lin, \"Agnostic notes on regression adjustments to experimental data: Reexamining Freedman's critique,\" *Annals of Applied Statistics*, vol. 7, no. 1, 2013.",
    "R. Kohavi, D. Tang, and Y. Xu, *Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing*. Cambridge University Press, 2020.",
    "A. Fabijan, P. Dmitriev, C. McFarland, L. Vermeer, H. Holmström Olsson, and J. Bosch, \"Diagnosing sample ratio mismatch in online controlled experiments,\" in *Proc. ACM SIGKDD*, 2019.",
    "Xie, Sharma, and Mehra, \"[Bài báo về thời lượng trình bày sản phẩm trong livestream],\" *Production and Operations Management*, vol. 34, no. 12, 2025, doi: 10.1177/10591478251314455.",
    "\"KuaiLive: A real-time interactive dataset for live streaming recommendation,\" in *Proc. SIGIR*, 2026; arXiv:2508.05633; dữ liệu: Zenodo record 16565801.",
    "S. Seabold and J. Perktold, \"Statsmodels: Econometric and statistical modeling with Python,\" in *Proc. 9th Python in Science Conference*, 2010.",
    "F. Pedregosa *et al.*, \"Scikit-learn: Machine learning in Python,\" *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.",
]
for i, rr in enumerate(refs, 1):
    para = w.p(f"[{i}] {rr}", indent=False)
    para.paragraph_format.left_indent = docx.shared.Cm(0.9)
    para.paragraph_format.first_line_indent = docx.shared.Cm(-0.9)

# ================================================================== PHỤ LỤC
w.page_break()
w.h1("PHỤ LỤC")
w.h2("1. Một số thành tích đạt được")
w.h3("1.1. Bài báo khoa học (nếu có)")
w.p("Chưa có.")
w.h3("1.2. Chứng nhận tham gia các cuộc thi/Giải thưởng/Chứng nhận khác (nếu có)")
w.p("Chưa có. Dự án LiveLift chưa tham dự và chưa đạt giải ở cuộc thi nào.")
w.h2("2. Minh chứng sản phẩm và kết quả")
w.table(["Hạng mục", "Đường dẫn / vị trí"], [
    ["Video giới thiệu giải pháp (3–5 phút)", VIDEO],
    ["Mã nguồn dự án LiveLift (ứng dụng, mô phỏng, phân tích)", REPO],
    ["Mã thực nghiệm lift ảo của đề tài", "thuc-nghiem/lift_ao_sim.py, thuc-nghiem/ve_hinh.py"],
    ["Kết quả từng lần lặp và bảng tổng hợp", "thuc-nghiem/ket-qua/*.csv, tong-hop.json"],
    ["Hiệu chỉnh KuaiLive", "analysis/calibration/kuailive_calibration.py; docs/benchmarks/kuailive-calibration.md"],
    ["Kiểm định LiveRoomSim", "docs/benchmarks/liveroom-kiem-dinh.md"],
], "Minh chứng sản phẩm và kết quả", widths=[6, 9.8])
w.p("Lệnh chạy lại thực nghiệm của đề tài:", indent=False)
w.code(["cd thuc-nghiem", "python lift_ao_sim.py --reps 200 --dml-reps 100 --out ket-qua", "python ve_hinh.py"])
w.h2("3. Đối chiếu sản phẩm đăng ký và sản phẩm đạt được")
w.table(["STT", "Sản phẩm đăng ký", "Sản phẩm đạt được", "Minh chứng"], [
    ["1", "Thực nghiệm placebo đo lift ảo", "Đạt – trên dữ liệu mô phỏng hiệu chỉnh theo KuaiLive (đăng ký: chia đôi người xem trên dữ liệu thật)", "Chương 4; ket-qua/"],
    ["2", "So sánh dashboard với hiệu chỉnh (FE, spline, DML)", "Đạt – 6 phương pháp, 2 kiểu người dẫn", "Bảng, Hình Chương 4"],
    ["3", "Lịch bốc thăm 5 phút, kiểm định ngẫu nhiên hoá", "Đạt – kèm thực nghiệm loại bỏ 5/10/15 phút", "Mục 4.4"],
    ["4", "Đối chứng với năm thiết kế switchback đã công bố", "Đạt một phần – tổng quan có so sánh; chưa chạy đối chứng định lượng", "Phần I.3"],
    ["5", "Phân tích bình luận thật KuaiLive-M3, dữ liệu Douyin", "Chưa đạt – chuyển sang hướng phát triển", "Phần III.4"],
    ["6", "Bảng điều khiển kiểm tra lift ảo, kết luận ĐỔI/GIỮ/ĐO THÊM", "Đạt một phần – trang kết quả và kết luận đã có; màn hình kiểm tra lift ảo chưa tích hợp", "Chương 5"],
], "Đối chiếu sản phẩm đăng ký và sản phẩm đạt được", widths=[1.1, 4.6, 6.6, 3.5], font=10.5)

d.save(OUT)
print("saved", OUT, "| hình:", w.n_fig, "| bảng:", w.n_tab)
