"""Dựng slide 5 phút cho buổi chấm vòng loại HUIT DSC 2026 (13:30 thứ Bảy 12/12/2026, Hội trường C).

    D:/AISC2026/livelift/.venv-docx/Scripts/python dung_slide.py
    -> HDSC2026_Fprinciples_PhatHienLiftAo_Slide.pptx, LOI-NOI-5-PHUT.md, hinh/*.png (cạnh tệp này)

Xuất PDF + PNG bằng PowerPoint (COM):
    powershell -NoProfile -ExecutionPolicy Bypass -File D:/AISC2026/AISC26_Vong2/xuat_com.ps1 `
        -Vao HDSC2026_Fprinciples_PhatHienLiftAo_Slide.pptx -ThuMuc png -Rong 1920
    rồi chuyển png/HDSC2026_Fprinciples_PhatHienLiftAo_Slide.pdf ra thư mục này.

Nguồn số DUY NHẤT: ../ON-TAP-VONG-LOAI-12-12.md mục 3 (bảng số có nhãn và phần "Chỉ nói khi được hỏi").
Lời nói từng slide nằm trong LOI bên dưới; script sinh ghi chú người nói trong PPTX và LOI-NOI-5-PHUT.md
từ cùng một chỗ, nên sửa lời nói ở đây rồi chạy lại.

Cổng kiểm chạy sau khi dựng (thoát mã 1 nếu có lỗi, tệp vẫn được lưu): chữ tràn hộp (đo bằng Segoe UI),
cỡ chữ thân < 20pt, dấu "—", từ cấm, số không có trong danh sách cho phép, tổng thời lượng lời nói.
"""

from __future__ import annotations

import random
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Pt

GOC = Path(__file__).resolve().parent
HDSC = GOC.parent
HINH_GOC = HDSC / "bao-cao" / "hinh"
HINH = GOC / "hinh"
TEN = "HDSC2026_Fprinciples_PhatHienLiftAo_Slide"
RA = GOC / f"{TEN}.pptx"
RA_LOI = GOC / "LOI-NOI-5-PHUT.md"
URL_KHO = "https://github.com/bminhnemhoi/AISC2026_LIVEFIT"

W, H = 13.333, 7.5
ML = 0.6
CW = W - 2 * ML
EMU_IN = 914400

PHONG = "Segoe UI"
PHONG_MONO = "Consolas"
TEP_PHONG = {False: "C:/Windows/Fonts/segoeui.ttf", True: "C:/Windows/Fonts/segoeuib.ttf"}
DONG = 1.33  # chiều cao dòng đơn của Segoe UI so với cỡ chữ

# Bảng màu: nền sáng, tương phản cao (các cặp chữ/nền đều >= 4,5:1, kiểm ở cuối).
NEN = "FAFAF7"
MUC = "12141C"
MUC_2 = "474C59"
KE = "D9DBE3"
THE = "FFFFFF"
XAM_NEN = "F0F0F4"
TIM = "7C6CFF"
TIM_DAM = "4B3BD1"
TIM_NEN = "EEEBFF"
DO = "B83A12"
DO_THANH = "E4572E"
DO_NEN = "FDEDE6"
XANH = "0B6B62"
XANH_THANH = "17A398"
XANH_NEN = "E2F3F0"
VANG = "8A3A06"
VANG_NEN = "FEF1CF"
CAM_THANH = "F2A541"
XAM_THANH = "9AA5B1"

NHAN = {
    "MP": ("MÔ PHỎNG", TIM_NEN, TIM_DAM),
    "THAT": ("THẬT", XANH_NEN, XANH),
    "QS": ("QUAN SÁT · ghim giả lập", VANG_NEN, VANG),
    "MH": ("MINH HOẠ · không phải số liệu", XAM_NEN, MUC_2),
    "THAT_CK": ("THẬT · dữ liệu công khai", XANH_NEN, XANH),
    "GT": ("GIẢ THUYẾT", XAM_NEN, MUC_2),
    "DD": ("ẢNH CHỤP BẢN DEMO · DÀN DỰNG", THE, MUC),
}

TU_CAM = ["đầu tiên", "tăng doanh số", "đột phá", "toàn diện", "nâng tầm", "hệ sinh thái", "then chốt",
          "cốt lõi", "không chỉ", "khúc", "khoá lịch", "SIMULATED", "Ho và cs", "KAIS"]  # fmt: skip
TEP_TU_CAM = GOC.parents[4] / "AISC26_Vong2" / "deck18" / "tu_cam.txt"
# Thêm cho slide này (soát 11/12): "bàn điều khiển" (dùng "bàn thí nghiệm"), "seed" (dùng "hạt giống"),
# "script" (dùng "mã"), khẳng định tuyệt đối "đã sẵn sàng".
TU_CAM_THEM = [r"bàn điều khiển", r"\bseed\b", r"\bscript\b", r"đã sẵn sàng", r"chúng em"]


def doc_tu_cam() -> list[str]:
    out = list(TU_CAM_THEM)
    if TEP_TU_CAM.exists():
        for d in TEP_TU_CAM.read_text(encoding="utf-8").splitlines():
            d = d.strip()
            if d and not d.startswith("#"):
                out.append(d)
    else:
        LOI_KIEM.append(f"không tìm thấy {TEP_TU_CAM}")
    return out


CHINH_TA = {"khóa": "khoá", "hóa": "hoá", "xóa": "xoá", "minh họa": "minh hoạ"}

# Số được phép xuất hiện trên slide: số trong ON-TAP mục 3 (bảng + "Chỉ nói khi được hỏi"), cộng các số
# không phải dữ liệu (ngày, số trang, thứ tự bước, tên giấy phép, điều thể lệ). Số nào ngoài danh sách là lỗi.
SO_ON_TAP = {
    "31,9", "91", "45,7", "99,5", "0,8", "27,0", "21,9", "27,3", "5,9", "6,9", "35", "31", "36", "46",
    "5", "6,0", "2,7", "9,3", "3", "120", "20", "33", "30", "56", "10", "48,5", "15", "42",
    "21", "1.157.314", "445.575", "0,09", "2,04", "19", "1", "0,016", "0,25", "134",
    "200", "100", "20261206", "400", "0", "22,5", "16",
    # Chỉ nói khi được hỏi (D1, D2)
    "6", "70,5", "93,5", "71", "7,0", "5,5", "9.641", "418", "56,9", "95", "37,3", "77,0",
    "1.453", "21,5", "17,0", "26,1", "14,5", "10,5", "4,6", "30,3", "95,4",
    # cập nhật 11/12: chạy bổ sung 3 phiên, 6 phiên ở +20%, sai số Monte Carlo
    "53,5", "28", "50", "7",
}  # fmt: skip
SO_KHONG_PHAI_DU_LIEU = {
    "2026", "12/12/2026", "11/12", "12/12", "2", "4", "4.0", "8.3", "7", "8", "9",  # ngày, trang, bước, giấy phép, điều
}  # fmt: skip

LOI_KIEM: list[str] = []  # lỗi của cổng kiểm
CHU_SLIDE: dict[int, list[str]] = {}  # chữ trên từng slide (để kiểm số và từ cấm)


# --- Lời nói (nguồn duy nhất cho ghi chú PPTX và LOI-NOI-5-PHUT.md) ---------------------------------
LOI = {
    1: ("Minh", "Bìa",
        "Kính chào hội đồng. Nhóm em là Fprinciples, Đại học Tôn Đức Thắng. "
        "Đề tài của nhóm là phát hiện lift ảo trên bảng điều khiển livestream bán hàng."),
    2: ("Minh", "Vấn đề",
        "Người bán livestream xem bảng điều khiển để biết ghim sản phẩm có hiệu quả không. "
        "Nhưng người dẫn có thể ghim đúng lúc phòng đông, hoặc lúc bình luận sôi nổi. "
        "Lúc đó, không ghim thì lượt bấm cũng đã cao. Bảng điều khiển tính luôn phần đó cho thẻ ghim. "
        "Nhóm gọi phần tăng giả này là lift ảo. Vậy lượt bấm tăng vì thẻ ghim, hay vì phòng đang đông?"),
    3: ("Luân", "Dữ liệu",
        "KuaiLive là bộ dữ liệu công khai, hơn một triệu phòng shop. Dữ liệu này không ghi lúc nào ghim, "
        "nên nhóm dùng nó để chỉnh mô phỏng cho giống thật. "
        "Một nửa lượt vào rời đi trong khoảng 5 giây, như lướt video ngắn. "
        "Bình luận thật ít hơn giả định cũ khoảng 15 lần."),
    4: ("Hiếu", "Phương pháp",
        "Dữ liệu thật không cho biết ghim có tác dụng thật hay không, nên nhóm thử như thử thuốc giả, "
        "trong mô phỏng: cho ghim không có tác dụng gì, rồi xem cách đo nào vẫn báo tăng. "
        "H1: người dẫn ghim lúc phòng đông, số người xem thì đo được. "
        "H2: ghim lúc bình luận sôi nổi, độ nóng của phòng thì không đo được. "
        "Nhóm so sáu cách đo, từ bảng điều khiển đến học máy kép."),
    5: ("Hiếu", "Kết quả",
        "Trong mô phỏng, ghim không có tác dụng gì, vậy mà bảng điều khiển vẫn báo tăng 31,9 phần trăm với H1 "
        "và 45,7 phần trăm với H2. Người bán dùng ngưỡng cộng 10 phần trăm sẽ tin nhầm 91 và 99,5 phần trăm số lần. "
        "Với H1, chia lượt bấm cho số người xem là hết lệch. "
        "Với H2 thì không: học máy kép vẫn còn 6,9 phần trăm, quyết định sai 31 phần trăm, gấp đôi H1 là 16. "
        "Mô hình không khử được thứ không đo được."),
    6: ("Hiếu", "Giải pháp",
        "Vì vậy nhóm chuyển sang thiết kế thí nghiệm. Chia phiên thành các khối 5 phút, bốc thăm khối nào bật ghim, "
        "khối nào tắt, niêm phong lịch trước khi lên sóng, rồi đọc bằng kiểm định ngẫu nhiên hoá. "
        "Trong mô phỏng, khi ghim không có tác dụng, cách này báo nhầm 6 phần trăm, sát mức 5 phần trăm, gần như không lệch. "
        "Khi ghim tăng thật 30 phần trăm, 3 phiên hai giờ phát hiện được 56 phần trăm số lần."),
    7: ("Tiến", "Sản phẩm",
        "Với LiveLift, người bán tạo phiên và bấm bốc thăm lịch trước khi lên sóng. "
        "Hệ thống lưu mã bốc thăm để ai cũng kiểm lại được. "
        "Trong bản demo, máy ghim theo lịch, còn màn hình người dẫn không hiện lịch. "
        "Sau phiên, máy báo ghim tăng bao nhiêu và chắc tới đâu, rồi chọn một trong ba: đổi, giữ, hoặc đo thêm."),
    8: ("Minh", "Hạn chế",
        "Hạn chế lớn nhất: nhóm chưa chạy phiên nào với người bán thật, nên chưa có số nào về doanh thu. "
        "Ba phiên là còn ít. KuaiLive là dữ liệu Trung Quốc. "
        "Việc tiếp theo là chạy thử với người bán thật theo lịch niêm phong; thẻ lịch, sổ ghi và mã phân tích "
        "đã có, còn chốt kế hoạch phân tích trước khi chạy."),
    9: ("Minh", "Kết",
        "Thông điệp của nhóm: đừng vội tin lift trên bảng điều khiển, hãy bốc thăm để đo. Xin cảm ơn hội đồng."),
}

GHI_CHU_DU_PHONG = {
    "D1": ("Minh (Hiếu bổ sung)",
           "Chỉ mở khi BGK hỏi \"có bằng chứng trên dữ liệu thật không\" hoặc \"phiếu đăng ký hứa phân tích dữ liệu "
           "thật\". Nói rõ: phân tích SAU hạn nộp, chưa có trong báo cáo; lần ghim là giả lập, không có tác động. "
           "Douyin: đặt ghim giả lúc phòng đông, bảng so sánh báo +56,9% dù không có tác động. KuaiLive chia đôi "
           "người xem: +21,5% mỗi người xem. Sáu cách hiệu chỉnh trên KuaiLive (chạy sau khi xem dữ liệu): từ âm "
           "14,5% đến +10,5%. Lịch bốc thăm trên KuaiLive báo nhầm 4,6%; cấy +30% thì ước lượng 30,3%, khoảng tin "
           "cậy 95% chứa giá trị thật 95,4% số lần. Nhãn: QUAN SÁT · ghim giả lập."),
    "D2": ("Hiếu",
           "Chỉ mở khi BGK hỏi \"phát hiện 56% có thấp quá không\" hoặc \"cần bao nhiêu phiên\". Cả ba mức 3, 6, "
           "10 phiên lấy từ cùng lần chạy bổ sung ngày 11/12 (khối 5 phút, cùng mô phỏng, chưa có trong báo cáo). "
           "Ở 3 phiên lần này cho 53,5% và 28%; bản nộp cho 56% và 33%: chênh do hạt giống khác, nằm trong sai số "
           "Monte Carlo khoảng ±7 điểm. Khoảng 10 phiên thì phát hiện trên 90% ở +30%. Báo nhầm vẫn sát mức 5%: "
           "7,0% (6 phiên) và 5,5% (10 phiên). Ở 3 phiên (bản nộp), 44% số lần không phát hiện: hệ thống báo ĐO THÊM, không "
           "phải kết luận sai. Thẻ độ dài khối (bản nộp, 3 phiên): 5 phút 56%, 10 phút 48,5%, 15 phút 42%; khối "
           "ngắn cho nhiều cặp so sánh hơn. Nhãn: MÔ PHỎNG."),
    "D3": ("Hiếu",
           "Chỉ mở khi BGK yêu cầu chạy lại (Điều 8.3). Chạy trên laptop A; chạy sẵn một lần trước giờ chấm. Thời "
           "gian chạy lại từ 4 đến 10 phút tuỳ máy (đo 11/12: 216 giây và 587 giây). Kiểm tra ngày 11/12: hai bảng "
           "tổng hợp khớp mọi chữ số hiển thị; 4.400 ước lượng quan sát (kể cả DML) và 1.800 ước lượng switchback "
           "trùng nhau, sai khác lớn nhất 3,5·10⁻¹⁴ (dưới 10⁻¹³). Môi trường: statsmodels 0.14.6, scikit-learn "
           "1.9.0, numpy 2.5.2; báo cáo ghi statsmodels 0.15 và scikit-learn 1.8, kết quả vẫn trùng. Nếu hỏi phiên "
           "bản thì nói đúng như vậy."),
}


# --- Ước lượng thời lượng nói ---------------------------------------------------------------------
TU_NGOAI = {"fprinciples": 4, "kuailive": 3, "livelift": 3, "livestream": 3, "h1": 2, "h2": 2, "spline": 1,
            "placebo": 3, "shop": 1, "lift": 1, "script": 1, "live": 1, "luân": 1}  # fmt: skip
CHU_SO = "không một hai ba bốn năm sáu bảy tám chín".split()


def doc_ba(n: int, day_du: bool) -> list[str]:
    tram, chuc, dv = n // 100, n // 10 % 10, n % 10
    out: list[str] = []
    if tram or day_du:
        out += [CHU_SO[tram], "trăm"]
    if chuc == 0:
        if dv and (tram or day_du):
            out += ["linh", CHU_SO[dv]]
        elif dv:
            out.append(CHU_SO[dv])
    elif chuc == 1:
        out += ["mười"] + ([CHU_SO[dv]] if dv else [])
    else:
        out += [CHU_SO[chuc], "mươi"] + ([CHU_SO[dv]] if dv else [])
    return out


def doc_so(n: int) -> list[str]:
    if n == 0:
        return ["không"]
    nhom, out = [], []
    while n:
        nhom.append(n % 1000)
        n //= 1000
    ten = ["", "nghìn", "triệu", "tỷ"]
    for i in range(len(nhom) - 1, -1, -1):
        if nhom[i]:
            out += doc_ba(nhom[i], i != len(nhom) - 1) + ([ten[i]] if ten[i] else [])
    return out


def so_am_tiet(loi: str) -> int:
    n = 0
    for tk in loi.split():
        t = tk.strip(".,:;!?()\"'“”").lower()
        if not t:
            continue
        if re.fullmatch(r"\d+(?:,\d+)?", t):
            nguyen, _, le = t.partition(",")
            n += len(doc_so(int(nguyen))) + ((1 + len(doc_so(int(le)))) if le else 0)
        else:
            n += TU_NGOAI.get(t, 1)
    return n


TOC_DO = 130  # âm tiết mỗi phút
NGHI_DOI_NGUOI = 2  # giây chuyển người nói


def giay(so: int) -> float:
    return so_am_tiet(LOI[so][2]) / TOC_DO * 60


# --- Tiện ích PPTX -------------------------------------------------------------------------------
def I(v: float) -> Emu:  # noqa: E743
    return Emu(int(round(v * EMU_IN)))


def rgb(h: str) -> RGBColor:
    return RGBColor.from_string(h)


_FONT_CACHE: dict = {}


def rong_pt(text: str, co: float, dam: bool) -> float:
    k = (dam,)
    if k not in _FONT_CACHE:
        _FONT_CACHE[k] = ImageFont.truetype(TEP_PHONG[dam], 200)
    return _FONT_CACHE[k].getlength(text) * co / 200


def so_dong(text: str, co: float, dam: bool, rong_in: float) -> int:
    rong = rong_in * 72
    tong = 0
    for doan in text.split("\n"):
        tu = doan.split(" ")
        dong, n = "", 1
        for t in tu:
            thu = (dong + " " + t).strip()
            if rong_pt(thu, co, dam) * 1.02 <= rong or not dong:
                dong = thu
            else:
                n += 1
                dong = t
        tong += n
    return tong


class Deck:
    def __init__(self) -> None:
        self.prs = Presentation()
        self.prs.slide_width = I(W)
        self.prs.slide_height = I(H)
        self.blank = self.prs.slide_layouts[6]
        self.so = 0
        self.s = None

    def moi(self, chinh: bool = True) -> None:
        self.s = self.prs.slides.add_slide(self.blank)
        self.so += 1
        CHU_SLIDE[self.so] = []
        nen = self.s.background.fill
        nen.solid()
        nen.fore_color.rgb = rgb(NEN)

    # Hình chữ nhật (bo góc nếu bo > 0)
    def hop(self, x, y, w, h, fill=THE, vien=None, bo=0.0, day=1.0):
        kieu = MSO_SHAPE.ROUNDED_RECTANGLE if bo else MSO_SHAPE.RECTANGLE
        sh = self.s.shapes.add_shape(kieu, I(x), I(y), I(w), I(h))
        if bo:
            sh.adjustments[0] = min(0.5, bo / min(w, h))
        if fill:
            sh.fill.solid()
            sh.fill.fore_color.rgb = rgb(fill)
        else:
            sh.fill.background()
        if vien:
            sh.line.color.rgb = rgb(vien)
            sh.line.width = Pt(day)
        else:
            sh.line.fill.background()
        sh.shadow.inherit = False
        sh.text_frame.text = ""
        return sh

    def chu(self, x, y, w, h, doan, co=20, mau=MUC, dam=False, can="l", neo="t", than=True, phong=PHONG,
            gian=1.0, kiem=True, cach=0):  # fmt: skip
        """doan: chuỗi, hoặc danh sách đoạn; mỗi đoạn là chuỗi hoặc danh sách (chữ, {co, dam, mau}).
        than=True: chữ thân, phải >= 20pt."""
        tb = self.s.shapes.add_textbox(I(x), I(y), I(w), I(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = I(0.04)
        tf.margin_top = tf.margin_bottom = I(0.02)
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[neo]
        if isinstance(doan, str):
            doan = [doan]
        cao = 0.0
        for i, d in enumerate(doan):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[can]
            p.line_spacing = gian
            if cach and i:
                p.space_before = Pt(cach)
            runs = [(d, {})] if isinstance(d, str) else d
            co_max = 0
            ca_doan = ""
            for text, st in runs:
                r = p.add_run()
                r.text = text
                f = r.font
                f.name = st.get("phong", phong)
                f.size = Pt(st.get("co", co))
                f.bold = st.get("dam", dam)
                f.color.rgb = rgb(st.get("mau", mau))
                co_max = max(co_max, st.get("co", co))
                ca_doan += text
                CHU_SLIDE[self.so].append(text)
                if than and st.get("than", True) and st.get("co", co) < 20:
                    LOI_KIEM.append(f"slide {self.so}: chữ thân {st.get('co', co)}pt < 20pt: {text[:40]!r}")
            dam_doan = any(st.get("dam", dam) for _, st in runs)
            cao += so_dong(ca_doan, co_max, dam_doan, w - 0.08) * co_max * DONG * gian / 72 + (cach / 72 if i else 0)
        if kiem and cao > h + 0.02:
            LOI_KIEM.append(f"slide {self.so}: chữ tràn hộp ({cao:.2f} > {h:.2f} in): {str(doan)[:60]!r}")
        return tb

    def nhan(self, x, y, loai: str, co=16, can="l"):
        """Chip nhãn số liệu. Trả về bề rộng (in)."""
        chu, nen, mau = NHAN[loai]
        w = rong_pt(chu, co, True) / 72 + 0.3
        h = co * 1.75 / 72
        if can == "r":
            x = x - w
        self.hop(x, y, w, h, fill=nen, vien=mau, bo=0.08, day=1.0)
        self.chu(x, y, w, h, chu, co=co, mau=mau, dam=True, can="c", neo="m", than=False, kiem=False)
        return w

    def tieu_de(self, chu: str, muc: str, co=34):
        self.chu(ML, 0.32, CW, 0.36, muc.upper(), co=15, mau=TIM_DAM, dam=True, than=False)
        self.chu(ML, 0.62, CW, 0.75, chu, co=co, dam=True)

    def chan(self, trang: str):
        self.hop(ML, 7.02, CW, 0.012, fill=KE)
        self.chu(ML, 7.07, 8, 0.32, "HUIT DSC 2026 · Vòng loại · Fprinciples · Phát hiện lift ảo", co=12,
                 mau=MUC_2, than=False)  # fmt: skip
        self.chu(W - ML - 3, 7.07, 3, 0.32, trang, co=12, mau=MUC_2, can="r", than=False)

    def anh(self, p: Path, x, y, w=None, h=None, vien=KE):
        pic = self.s.shapes.add_picture(str(p), I(x), I(y), I(w) if w else None, I(h) if h else None)
        if vien:
            pic.line.color.rgb = rgb(vien)
            pic.line.width = Pt(1)
        return pic

    def ghi_chu(self, text: str):
        self.s.notes_slide.notes_text_frame.text = text


# --- Ảnh giao diện: cắt và che số không thuộc bảng ------------------------------------------------
def anh_ban_dieu_khien() -> Path:
    im = Image.open(HINH_GOC / "l3-07-ban-dieu-khien.png").convert("RGB")
    nen = im.getpixel((1000, 200))
    ve = ImageDraw.Draw(im)
    # Che "Đang ghim: —", "NGƯỜI XEM 0", "LƯỢT BẤM / PHÚT —" và "đã qua 21% khối": số trên ảnh phải
    # nằm trong bảng ON-TAP mục 3, và chữ trên slide không có dấu "—".
    ve.rectangle((1270, 122, 1588, 276), fill=nen)
    ve.rectangle((1472, 280, 1588, 304), fill=nen)
    # Che đồng hồ "CÒN ĐẾN RANH GIỚI KHỐI 08:03": ảnh gốc là phiên 90 phút, không khớp lịch ở slide 6.
    ve.rectangle((245, 148, 720, 262), fill=nen)
    out = im.crop((12, 118, 1590, 350))
    p = HINH / "ban-thi-nghiem-cat.png"
    out.save(p)
    return p


def anh_man_nguoi_dan() -> Path:
    im = Image.open(HINH_GOC / "l3-11-host-da-ghim.png").convert("RGB")
    out = im.crop((330, 395, 1270, 590))  # "SẢN PHẨM ĐANG GHIM · Son kem lì đỏ cam", bỏ giá và tồn kho
    p = HINH / "man-nguoi-dan-cat.png"
    out.save(p)
    return p


def anh_qr() -> Path:
    import qrcode

    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=16, border=2)
    q.add_data(URL_KHO)
    q.make(fit=True)
    p = HINH / "qr-repo.png"
    q.make_image(fill_color="#12141C", back_color="white").convert("RGB").save(p)
    return p


# --- Các slide ------------------------------------------------------------------------------------
N_CHINH = 9
TAT_O = "C9CCD6"  # ô TẮT: xám đủ đậm để máy chiếu không làm mất


def ghi_chu_chinh(so: int) -> str:
    nguoi, nhan, loi = LOI[so]
    return f"[{nguoi} · {nhan} · khoảng {round(giay(so))} giây]\n\n{loi}"


def s1(d: Deck):
    d.moi()
    d.hop(0, 0, 0.28, H, fill=TIM)
    d.chu(ML + 0.2, 0.75, 11, 0.4, "HUIT DATA SCIENCE CHALLENGE 2026 · VÒNG LOẠI · 12/12/2026", co=16,
          mau=TIM_DAM, dam=True, than=False)  # fmt: skip
    d.chu(ML + 0.2, 1.35, 12, 1.2, "Phát hiện lift ảo", co=60, dam=True)
    d.chu(ML + 0.2, 2.55, 11.5, 0.7, "trên bảng điều khiển livestream bán hàng", co=30, mau=MUC_2)
    d.chu(ML + 0.2, 3.35, 11.5, 0.6, [[("Dự án ", {}), ("LiveLift", {"dam": True, "mau": TIM_DAM})]], co=24)
    d.hop(ML + 0.2, 4.25, 5.2, 0.012, fill=KE)
    d.chu(ML + 0.2, 4.45, 11.5, 0.55, [[("Đội Fprinciples", {"dam": True}),
                                        ("  ·  Trường Đại học Tôn Đức Thắng (đội khách)", {"mau": MUC_2})]], co=24)  # fmt: skip
    d.chu(ML + 0.2, 5.15, 11.8, 1.3, [
        [("Ngô Bình Minh", {"dam": True}), (" (nhóm trưởng)", {"mau": MUC_2})],
        "Ngô Lâm Tiến  ·  Ngô Đặng Trọng Hiếu  ·  Phùng Hữu Luân",
    ], co=22, gian=1.1)  # fmt: skip
    d.ghi_chu(ghi_chu_chinh(1))


def s2(d: Deck):
    d.moi()
    d.tieu_de("Bảng điều khiển trộn thẻ ghim với thời điểm ghim", "Vấn đề")
    d.hop(ML, 1.55, CW, 1.25, fill=TIM_NEN, bo=0.14)
    d.chu(ML + 0.3, 1.55, CW - 0.6, 1.25, "Lượt bấm tăng vì thẻ ghim, hay vì phòng đông?", co=34, dam=True,
          mau=TIM_DAM, can="c", neo="m")  # fmt: skip
    # Sơ đồ minh hoạ: người xem theo thời gian, ghim rơi vào lúc đông
    x0, y0, rong, cao = ML, 3.2, 6.4, 2.85
    d.chu(x0, y0 - 0.05, 3.5, 0.4, "Người xem trong phòng", co=18, mau=MUC_2, dam=True, than=False)
    d.nhan(x0 + rong, y0 - 0.02, "MH", co=14, can="r")
    cot = [3, 4, 6, 8, 9, 6, 4, 3, 3, 5, 8, 10, 9, 6, 4, 3]
    day = y0 + cao
    bw = rong / len(cot)
    for i, v in enumerate(cot):
        hh = v / 10 * (cao - 0.6)
        d.hop(x0 + i * bw + 0.04, day - hh, bw - 0.08, hh, fill=DO_THANH if v >= 8 else XAM_THANH)
    d.hop(x0, day, rong, 0.015, fill=MUC_2)
    d.chu(x0, day + 0.04, rong, 0.4, "thời gian trong phiên  →", co=18, mau=MUC_2, than=False)
    d.hop(x0 + 0.02, day + 0.53, 0.24, 0.24, fill=DO_THANH)
    d.chu(x0 + 0.32, day + 0.45, 2.2, 0.4, "người dẫn ghim", co=18, mau=MUC, than=False)
    d.hop(x0 + 2.6, day + 0.53, 0.24, 0.24, fill=XAM_THANH)
    d.chu(x0 + 2.9, day + 0.45, 2.6, 0.4, "không ghim", co=18, mau=MUC, than=False)
    xr = 7.45
    d.chu(xr, 3.1, W - ML - xr, 3.85, [
        [("Người dẫn có thể ghim lúc phòng đông", {"dam": True}), (", bình luận sôi nổi.", {})],
        "Lúc đó, không ghim thì lượt bấm cũng đã cao.",
        [("Lift ảo", {"dam": True, "mau": DO}), (" = phần tăng mà thẻ ghim không gây ra.", {})],
        [("Người bán có thể dựa vào nó để quyết định: ", {"mau": MUC_2}),
         ("ghim tiếp món này không?", {"dam": True})],
    ], co=21, gian=1.0, cach=8)  # fmt: skip
    d.chan(f"2 / {N_CHINH}")
    d.ghi_chu(ghi_chu_chinh(2))


def o_so(d: Deck, x, y, w, h, so: str, chu: str, mau_so=MUC, co_so=40, loai: str | None = None):
    d.hop(x, y, w, h, fill=THE, vien=KE, bo=0.1)
    d.chu(x + 0.2, y + 0.1, w - 0.4, 0.8, so, co=co_so, dam=True, mau=mau_so)
    d.chu(x + 0.2, y + 0.1 + co_so * 1.4 / 72, w - 0.4, h - 0.2 - co_so * 1.4 / 72, chu, co=20, mau=MUC_2)
    if loai:
        d.nhan(x + w - 0.15, y + 0.15, loai, co=14, can="r")


def s3(d: Deck):
    d.moi()
    d.tieu_de("Dữ liệu thật KuaiLive để hiệu chỉnh mô phỏng", "Dữ liệu")
    d.chu(ML, 1.42, 3.2, 0.48, "KuaiLive (Kuaishou)", co=22, dam=True)
    d.nhan(ML + 3.25, 1.47, "THAT_CK", co=14)
    w3 = (CW - 0.4) / 3
    for i, (so, chu) in enumerate([("21 ngày", "dữ liệu"), ("1.157.314", "phòng shop"),
                                   ("445.575", "lượt vào có thời gian xem")]):  # fmt: skip
        o_so(d, ML + i * (w3 + 0.2), 1.98, w3, 1.35, so, chu, mau_so=XANH, co_so=36)
    hang = [
        ("Ở lại: trung vị 0,09 phút (khoảng 5 giây)", "→ Lướt như video ngắn: lượng người đổi từng phút.", None),
        ("Bình luận: 0,016 lượt / người xem / phút", "→ Giả định cũ 0,25: cao hơn khoảng 15 lần.", "GT"),
        ("Phiên shop: trung vị 134 phút", "→ Mô phỏng dùng phiên 120 phút.", None),
    ]  # fmt: skip
    for i, (so, y_nghia, nhan_phai) in enumerate(hang):
        yy = 3.47 + i * 0.86
        d.hop(ML, yy, CW, 0.78, fill=THE, vien=KE, bo=0.08)
        d.chu(ML + 0.2, yy, 5.95, 0.78, [[(so, {"dam": True})]], co=20, neo="m")
        d.nhan(ML + 6.2, yy + 0.22, "THAT", co=14)
        rong_phai = CW - 7.25 - (1.55 if nhan_phai else 0.1)
        d.chu(ML + 7.1, yy, rong_phai, 0.78, y_nghia, co=20, mau=MUC_2, neo="m")
        if nhan_phai:
            d.nhan(W - ML - 0.15, yy + 0.22, nhan_phai, co=14, can="r")
    d.chu(ML, 6.15, CW, 0.45, "Dữ liệu không ghi lúc nào ghim, nên chỉ dùng để chỉnh mô phỏng.", co=20, dam=True)
    d.chu(ML, 6.6, CW, 0.36, "Dữ liệu công khai, giấy phép CC BY-NC-SA 4.0, dùng cho nghiên cứu.", co=16,
          mau=MUC_2, than=False)  # fmt: skip
    d.chan(f"3 / {N_CHINH}")
    d.ghi_chu(ghi_chu_chinh(3))


def s4(d: Deck):
    d.moi()
    d.tieu_de("Cho ghim không tác dụng: cách đo nào vẫn báo tăng?", "Phương pháp · thử giả trong mô phỏng",
              co=32)  # fmt: skip
    d.hop(ML, 1.5, CW, 0.85, fill=DO_NEN, bo=0.1)
    d.chu(ML + 0.25, 1.5, CW - 0.5, 0.85, [[("Trong mô phỏng, tác động thật của ghim = 0.", {"dam": True, "mau": DO}),
                                             ("  Mọi mức tăng đo được là sai lệch.", {})]],
          co=22, neo="m")  # fmt: skip
    w2 = (CW - 0.3) / 2
    the = [
        ("H1 · ghim theo đám đông", "Ghim khi người xem tăng.", "Gây nhầm: số người xem → ", "đo được", XANH,
         "Ghim 36% thời gian"),
        ("H2 · ghim theo không khí bình luận", "Ghim khi bình luận sôi nổi.", "Gây nhầm: độ nóng → ",
         "không đo được", DO, "Ghim 46% thời gian"),
    ]  # fmt: skip
    for i, (ten, cach, nhieu, do_duoc, mau, ti_le) in enumerate(the):
        x = ML + i * (w2 + 0.3)
        d.hop(x, 2.55, w2, 1.85, fill=THE, vien=KE, bo=0.1)
        d.chu(x + 0.25, 2.65, w2 - 0.5, 0.5, ten, co=22, dam=True)
        d.chu(x + 0.25, 3.2, w2 - 0.5, 0.75, [cach, [(nhieu, {}), (do_duoc, {"dam": True, "mau": mau})]], co=20)
        d.chu(x + 0.25, 3.95, w2 - 2.2, 0.42, ti_le, co=20, mau=MUC_2)
        d.nhan(x + w2 - 0.2, 4.0, "MP", co=14, can="r")
    d.chu(ML, 4.58, CW, 0.45, "6 cách đo, từ đơn giản đến phức tạp", co=20, dam=True)
    cach = [["Bảng điều", "khiển"], ["Chuẩn hoá", "người xem"], ["Hiệu ứng", "cố định"], ["Spline", "thời gian"],
            ["Spline", "+ biến trễ"], ["Học máy kép", "(DML)"]]  # fmt: skip
    g = 0.14
    wc = (CW - 5 * g) / 6
    for i, c in enumerate(cach):
        x = ML + i * (wc + g)
        d.hop(x, 5.08, wc, 1.05, fill=DO_NEN if i == 0 else XAM_NEN, bo=0.08)
        d.chu(x + 0.06, 5.08, wc - 0.12, 1.05, c, co=20, dam=i == 0, mau=DO if i == 0 else MUC, can="c", neo="m")
    d.chu(ML, 6.3, CW - 1.7, 0.45, "200 lần lặp (học máy kép 100) · 3 phiên × 120 phút · hạt giống 20261206",
          co=20, mau=MUC_2)  # fmt: skip
    d.nhan(W - ML, 6.33, "MP", co=14, can="r")
    d.chan(f"4 / {N_CHINH}")
    d.ghi_chu(ghi_chu_chinh(4))


def s5(d: Deck):
    d.moi()
    d.tieu_de("Ghim không tác dụng, bảng điều khiển vẫn báo tăng", "Kết quả · trong mô phỏng, tác động thật = 0")
    wl = 5.0
    for i, (ten, so, sai, them, mau_them) in enumerate([
        ("H1 · theo đám đông", "+31,9%", "91%", "Chuẩn hoá người xem: +0,8%", XANH),
        ("H2 · theo bình luận", "+45,7%", "99,5%", "Gây nhầm không đo được", MUC_2),
    ]):  # fmt: skip
        y = 1.5 + i * 2.62
        d.hop(ML, y, wl, 2.45, fill=THE, vien=KE, bo=0.1)
        d.chu(ML + 0.22, y + 0.1, wl - 1.85, 0.45, ten, co=20, dam=True)
        d.nhan(ML + wl - 0.18, y + 0.14, "MP", co=14, can="r")
        d.chu(ML + 0.18, y + 0.5, 2.6, 0.9, so, co=46, dam=True, mau=DO)
        d.chu(ML + 2.8, y + 0.58, wl - 2.85, 0.8, ["báo trên", "bảng điều khiển"], co=20, mau=MUC_2)
        d.chu(ML + 0.15, y + 1.4, wl - 0.2, 0.48, [[("Quyết định sai ", {}),
                                                   ("(ngưỡng +10%)", {"co": 18, "mau": MUC_2, "than": False}),
                                                   (": ", {}), (sai, {"dam": True, "mau": DO})]],
              co=20, kiem=False)  # fmt: skip
        d.chu(ML + 0.22, y + 1.88, wl - 0.4, 0.45, them, co=20, mau=mau_them, dam=i == 0)
    xr = ML + wl + 0.3
    wr = W - ML - xr
    d.hop(xr, 1.5, wr, 5.07, fill=THE, vien=KE, bo=0.1)
    d.chu(xr + 0.25, 1.58, wr - 1.75, 0.5, "H2 · hiệu chỉnh vẫn lệch", co=22, dam=True)
    d.nhan(xr + wr - 0.2, 1.64, "MP", co=14, can="r")
    hang = [("Bảng điều khiển", 45.7, None), ("Chuẩn hoá người xem", 27.0, None), ("Hiệu ứng cố định", 21.9, None),
            ("Spline thời gian", 27.3, None), ("Spline + biến trễ", 5.9, "quyết định sai 35%"),
            ("Học máy kép (DML)", 6.9, "quyết định sai 31%")]  # fmt: skip
    xl, wlab = xr + 0.25, 2.9
    x0 = xl + wlab + 0.1
    wbar = wr - wlab - 0.25 - 0.1 - 1.3
    y0, rh = 2.25, 0.62
    for i, (ten, v, sai) in enumerate(hang):
        y = y0 + i * rh
        d.chu(xl, y, wlab, rh, ten, co=20, neo="m", dam=i == 0)
        bw = max(0.05, v / 46 * wbar)
        d.hop(x0, y + 0.12, bw, rh - 0.24, fill=DO_THANH if i == 0 else CAM_THANH)  # mọi cách hiệu chỉnh vẫn lệch
        d.chu(x0 + bw + 0.06, y, 1.2, rh, f"+{v:.1f}%".replace(".", ","), co=20, dam=True, neo="m")
        if sai:
            d.chu(x0 + bw + 1.0, y, 2.28, rh, sai, co=18, mau=DO, neo="m", than=False)
    d.hop(x0, y0 - 0.05, 0.02, rh * 6 + 0.1, fill=MUC)
    d.chu(xl, y0 + rh * 6 + 0.06, wr - 0.5, 0.4, "Vạch đen: tác động thật = 0", co=18, mau=MUC_2, than=False)
    d.chan(f"5 / {N_CHINH}")
    d.ghi_chu(ghi_chu_chinh(5))


def s6(d: Deck):
    d.moi()
    d.tieu_de("Giải pháp: bốc thăm bật/tắt ghim theo khối 5 phút", "Thiết kế thí nghiệm")
    wl = 6.15
    d.chu(ML, 1.5, wl - 2.2, 0.4, "Lịch một phiên", co=18, mau=MUC_2, dam=True, than=False)
    d.nhan(ML + wl, 1.52, "MH", co=14, can="r")
    lich = [1] * 12 + [0] * 12
    random.Random(7).shuffle(lich)
    bw = wl / len(lich)
    for i, b in enumerate(lich):
        d.hop(ML + i * bw + 0.015, 2.0, bw - 0.03, 0.55, fill=TIM if b else TAT_O, vien=None if b else "8C91A0",
              day=0.75)  # fmt: skip
    d.hop(ML, 2.68, 0.24, 0.24, fill=TIM)
    d.chu(ML + 0.3, 2.6, 2.2, 0.4, "BẬT: máy ghim", co=18, than=False)
    d.hop(ML + 2.35, 2.68, 0.24, 0.24, fill=TAT_O, vien="8C91A0", day=0.75)
    d.chu(ML + 2.65, 2.6, 3.5, 0.4, "TẮT: máy không can thiệp", co=18, than=False)
    buoc = [("1", "Bốc thăm", "khối nào bật, khối nào tắt"),
            ("2", "Niêm phong lịch", "trước khi lên sóng, lưu mã bốc thăm"),
            ("3", "Kiểm định ngẫu nhiên hoá", "đọc kết quả theo đúng cách bốc thăm")]  # fmt: skip
    for i, (so, ten, mo) in enumerate(buoc):
        y = 3.2 + i * 1.18
        d.hop(ML, y, 0.62, 0.62, fill=TIM_DAM, bo=0.31)
        d.chu(ML, y, 0.62, 0.62, so, co=24, dam=True, mau=THE, can="c", neo="m", than=False)
        d.chu(ML + 0.8, y - 0.08, wl - 0.8, 1.05, [[(ten, {"dam": True})], [(mo, {"mau": MUC_2})]], co=22)
    xr = ML + wl + 0.35
    wr = W - ML - xr
    # Ô 1: báo nhầm
    d.hop(xr, 1.5, wr, 2.45, fill=THE, vien=KE, bo=0.1)
    d.chu(xr + 0.22, 1.58, wr - 1.9, 0.45, "Khi ghim không tác dụng", co=20, dam=True)
    d.nhan(xr + wr - 0.18, 1.62, "MP", co=14, can="r")
    d.chu(xr + 0.22, 2.08, wr - 0.4, 1.8, [
        [("Báo nhầm 6,0%", {"dam": True, "mau": XANH, "co": 32})],
        [("(KTC 95%: 2,7–9,3%)", {"mau": MUC_2})],
        "sát mức 5% cho phép,",
        "gần như không lệch",
    ], co=20)  # fmt: skip
    # Ô 2: phát hiện khi có tác động thật
    d.hop(xr, 4.15, wr, 2.6, fill=THE, vien=KE, bo=0.1)
    d.chu(xr + 0.22, 4.22, wr - 1.9, 0.8, ["Khi ghim tăng thật", "3 phiên × 120 phút"], co=20, dam=True)
    d.nhan(xr + wr - 0.18, 4.27, "MP", co=14, can="r")
    d.chu(xr + 0.22, 5.1, wr - 0.4, 1.5, [
        [("+30%: phát hiện 56%", {"dam": True, "mau": XANH, "co": 32})],
        "+20%: phát hiện 33%",
    ], co=20)  # fmt: skip
    d.chan(f"6 / {N_CHINH}")
    d.ghi_chu(ghi_chu_chinh(6))


def s7(d: Deck, p_ban: Path, p_dan: Path):
    d.moi()
    d.tieu_de("Sản phẩm LiveLift: bốc lịch, chạy phiên, đọc kết luận", "Sản phẩm")
    ti = Image.open(p_ban).size
    h_anh = CW * ti[1] / ti[0]
    d.anh(p_ban, ML, 1.5, w=CW)
    d.nhan(W - ML - 0.15, 1.62, "DD", co=14, can="r")
    d.chu(ML, 1.52 + h_anh, CW, 0.42,
          "Ảnh chụp bàn thí nghiệm LiveLift (bản demo): khối hiện tại và lịch BẬT/TẮT, chỉ người bán thấy",
          co=18, mau=MUC_2, than=False)  # fmt: skip
    y = 1.5 + h_anh + 0.55
    hb = 6.4 - y
    buoc = [("1  Tạo phiên", "và danh sách sản phẩm"),
            ("2  Bốc thăm lịch", "trước khi lên sóng, lưu mã bốc thăm"),
            ("3  Chạy phiên", "ghim theo lịch; người dẫn không thấy lịch"),
            ("4  Kết quả", "ghim tăng bao nhiêu, chắc tới đâu")]  # fmt: skip
    g = 0.16
    wb = (CW - 3 * g) / 4
    for i, (ten, mo) in enumerate(buoc):
        x = ML + i * (wb + g)
        d.hop(x, y, wb, hb, fill=THE, vien=KE, bo=0.1)
        d.chu(x + 0.18, y + 0.1, wb - 0.3, 0.45, ten, co=22, dam=True, mau=TIM_DAM)
        d.chu(x + 0.18, y + 0.55, wb - 0.3, {2: hb - 1.25, 3: 0.8}.get(i, hb - 0.65), mo, co=20, mau=MUC_2)
    x3 = ML + 2 * (wb + g)
    ti2 = Image.open(p_dan).size
    w_dan = wb - 0.36
    d.anh(p_dan, x3 + 0.18, y + hb - 0.12 - w_dan * ti2[1] / ti2[0], w=w_dan)
    # Ba kết luận: hai ô bằng nhau ở hàng trên, ĐO THÊM cả hàng dưới, cùng mép trái và phải.
    x4 = ML + 3 * (wb + g) + 0.18
    wtrong = wb - 0.36
    wn = (wtrong - 0.1) / 2
    for ten, nen, mau, xc, wc, yc in [("ĐỔI", DO_NEN, DO, x4, wn, y + hb - 1.12),
                                      ("GIỮ", XANH_NEN, XANH, x4 + wn + 0.1, wn, y + hb - 1.12),
                                      ("ĐO THÊM", TIM_NEN, TIM_DAM, x4, wtrong, y + hb - 0.6)]:  # fmt: skip
        d.hop(xc, yc, wc, 0.46, fill=nen, vien=mau, bo=0.08)
        d.chu(xc, yc, wc, 0.46, ten, co=20, dam=True, mau=mau, can="c", neo="m", than=False, kiem=False)
    d.chu(ML, 6.5, CW, 0.45, "Bản demo: máy tự ghim · TikTok, Facebook: ghim tay theo thẻ lịch · Shopee: API, chưa nối",
          co=18, mau=MUC_2, than=False)  # fmt: skip
    d.chan(f"7 / {N_CHINH}")
    d.ghi_chu(ghi_chu_chinh(7))


def s8(d: Deck):
    d.moi()
    d.tieu_de("Hạn chế và bước tiếp theo", "Nói thẳng")
    wl = 3.9
    d.hop(ML, 1.5, wl, 5.2, fill=DO_NEN, bo=0.12)
    d.chu(ML + 0.3, 1.6, wl - 0.6, 2.25, "0", co=120, dam=True, mau=DO, than=False)
    d.chu(ML + 0.3, 3.85, wl - 0.6, 1.3, "phiên thử với người bán thật", co=26, dam=True)
    d.nhan(ML + 0.3, 5.3, "THAT", co=16)
    d.chu(ML + 0.3, 5.85, wl - 0.45, 0.8, ["Chưa có số nào", "về doanh thu."], co=20, mau=MUC_2)
    xr = ML + wl + 0.4
    wr = W - ML - xr
    d.chu(xr, 1.5, wr, 0.5, "Hạn chế", co=24, dam=True, mau=DO)
    d.chu(xr, 2.05, wr - 1.6, 0.5, [[("3 phiên: phát hiện 56% ở +30%", {"dam": True}), (", còn ít", {})]], co=20)
    d.nhan(xr + wr, 2.1, "MP", co=14, can="r")
    d.chu(xr, 2.6, wr, 1.2, [
        "KuaiLive từ Trung Quốc, chưa kiểm chứng ở Việt Nam.",
        "Chưa mô hình hoá việc người dẫn đổi cách nói.",
    ], co=20, cach=6)  # fmt: skip
    d.hop(xr, 3.95, wr, 0.012, fill=KE)
    d.chu(xr, 4.1, wr, 0.5, "Bước tiếp theo", co=24, dam=True, mau=XANH)
    d.chu(xr, 4.65, wr, 2.2, [
        [("Chạy thử với người bán thật", {"dam": True}), (" theo lịch niêm phong.", {})],
        "Thẻ lịch, sổ ghi và mã phân tích đã có.",
        "Còn chốt kế hoạch phân tích trước khi chạy.",
        "Nối Shopee API để máy tự ghim trên sàn.",
    ], co=20, cach=6)  # fmt: skip
    d.chan(f"8 / {N_CHINH}")
    d.ghi_chu(ghi_chu_chinh(8))


def s9(d: Deck, p_qr: Path):
    d.moi()
    d.hop(0, 0, 0.28, H, fill=TIM)
    d.chu(ML + 0.2, 0.9, 9.2, 2.55, [
        "Đừng vội tin lift",
        "trên bảng điều khiển.",
        [("Hãy bốc thăm để đo.", {"mau": TIM_DAM})],
    ], co=40, dam=True, gian=1.05)  # fmt: skip
    d.chu(ML + 0.2, 3.6, 9.0, 0.8, "Cảm ơn hội đồng.", co=32, dam=True)
    d.chu(ML + 0.2, 4.45, 9.0, 0.5, "Mã nguồn, dữ liệu mẫu, lệnh chạy lại:", co=20, mau=MUC_2)
    d.chu(ML + 0.2, 4.9, 9.2, 0.5, "github.com/bminhnemhoi/AISC2026_LIVEFIT", co=22, dam=True, mau=TIM_DAM)
    d.chu(ML + 0.2, 5.75, 9.4, 0.9, [
        [("Đội Fprinciples", {"dam": True}), (" · Trường Đại học Tôn Đức Thắng", {"mau": MUC_2})],
        "Ngô Bình Minh · Ngô Lâm Tiến · Ngô Đặng Trọng Hiếu · Phùng Hữu Luân",
    ], co=18, than=False)  # fmt: skip
    d.anh(p_qr, 10.15, 1.6, w=2.55, vien=KE)
    d.chu(10.15, 4.2, 2.55, 0.4, "mã nguồn", co=16, mau=MUC_2, can="c", than=False)
    d.chan(f"9 / {N_CHINH}")
    d.ghi_chu(ghi_chu_chinh(9))


def dau_du_phong(d: Deck, ma: str, tieu_de: str, phu: str):
    d.moi()
    d.hop(0, 0, W, 0.16, fill=VANG_NEN)
    d.chu(ML, 0.32, CW, 0.36, f"DỰ PHÒNG {ma[1]} · CHỈ MỞ KHI ĐƯỢC HỎI", co=15, mau=VANG, dam=True, than=False)
    d.chu(ML, 0.62, CW, 0.75, tieu_de, co=32, dam=True)
    d.chu(ML, 1.32, CW, 0.45, phu, co=18, mau=MUC_2, than=False)


def d1(d: Deck):
    dau_du_phong(d, "D1", "Dữ liệu thật, ghim giả lập: lift ảo vẫn xuất hiện",
                 "Phân tích sau hạn nộp, chưa có trong báo cáo. Lần ghim là giả lập, không có tác động thật.")
    w2 = (CW - 0.3) / 2
    for i, (ten, co_mau, so, kh, chu) in enumerate([
        ("Douyin", "9.641 lượt giới thiệu · 418 phiên", "+56,9%", "KTC 95%: 37,3% đến 77,0%",
         "Báo tăng dù ghim không có tác động."),
        ("KuaiLive", "1.453 phòng · chia đôi người xem", "+21,5%", "KTC 95%: 17,0% đến 26,1%",
         "Mỗi người xem, ghim giả lúc phòng đông."),
    ]):  # fmt: skip
        x = ML + i * (w2 + 0.3)
        d.hop(x, 1.95, w2, 2.85, fill=THE, vien=KE, bo=0.1)
        d.chu(x + 0.25, 2.02, w2 - 3.2, 0.5, ten, co=24, dam=True)
        d.nhan(x + w2 - 0.2, 2.08, "QS", co=14, can="r")
        d.chu(x + 0.25, 2.55, w2 - 0.5, 0.45, co_mau, co=20, mau=MUC_2)
        d.chu(x + 0.25, 3.0, 2.8, 0.9, so, co=46, dam=True, mau=DO)
        d.chu(x + 2.95, 3.08, w2 - 3.1, 0.8, kh, co=20, mau=MUC_2)
        d.chu(x + 0.25, 3.92, w2 - 0.5, 0.8, chu, co=20)
    d.hop(ML, 4.95, CW, 1.8, fill=THE, vien=KE, bo=0.1)
    d.nhan(W - ML - 0.2, 5.03, "QS", co=14, can="r")
    d.chu(ML + 0.25, 5.45, CW - 0.5, 1.25, [
        [("KuaiLive · sáu cách hiệu chỉnh", {"dam": True}),
         (" (chạy sau khi xem dữ liệu): từ −14,5% đến +10,5%.", {})],
        [("KuaiLive · lịch bốc thăm, thí nghiệm 3 phòng:", {"dam": True}),
         (" báo nhầm 4,6%; cấy +30% thì ước lượng 30,3%, KTC 95% chứa giá trị thật 95,4% số lần.", {})],
    ], co=20, cach=8)  # fmt: skip
    d.chan("Dự phòng D1")
    d.ghi_chu(f"[{GHI_CHU_DU_PHONG['D1'][0]} · dự phòng]\n\n{GHI_CHU_DU_PHONG['D1'][1]}")


def d2(d: Deck):
    dau_du_phong(d, "D2", "Cần bao nhiêu phiên để phát hiện tác động?",
                 "Chạy bổ sung 11/12, chưa có trong báo cáo. Cùng mô phỏng, khối 5 phút.")
    xr, wr = ML, 7.3
    d.hop(xr, 1.95, wr, 4.8, fill=THE, vien=KE, bo=0.1)
    d.chu(xr + 0.25, 2.03, wr - 2.0, 0.5, "Phát hiện theo số phiên", co=22, dam=True)
    d.nhan(xr + wr - 0.2, 2.09, "MP", co=14, can="r")
    d.hop(xr + 0.27, 2.68, 0.24, 0.24, fill=XANH_THANH)
    d.chu(xr + 0.57, 2.6, 2.6, 0.4, "tác động thật +30%", co=18, than=False)
    d.hop(xr + 3.2, 2.68, 0.24, 0.24, fill=XAM_THANH)
    d.chu(xr + 3.5, 2.6, 2.6, 0.4, "tác động thật +20%", co=18, than=False)
    hang = [("3 phiên", 53.5, 28.0), ("6 phiên", 70.5, 50.0), ("10 phiên", 93.5, 71.0)]
    wbar = wr - 0.25 - 1.6 - 1.4
    for i, (ten, a, b) in enumerate(hang):
        y = 3.15 + i * 0.95
        d.chu(xr + 0.25, y, 1.6, 0.8, ten, co=22, dam=True, neo="m")
        for k, (v, mau) in enumerate([(a, XANH_THANH), (b, XAM_THANH)]):
            yy = y + 0.04 + k * 0.38
            bw = v / 100 * wbar
            d.hop(xr + 1.85, yy, bw, 0.32, fill=mau)
            d.chu(xr + 1.92 + bw, yy - 0.06, 1.3, 0.44, f"{v:g}%".replace(".", ","), co=20, dam=k == 0,
                  kiem=False)  # fmt: skip
    d.chu(xr + 0.25, 6.0, wr - 0.5, 0.72,
          "Bản nộp, 3 phiên: 56% / 33%; chênh do hạt giống khác, trong sai số Monte Carlo khoảng ±7 điểm.",
          co=16, mau=MUC_2, than=False)  # fmt: skip
    x2 = xr + wr + 0.3
    w2 = W - ML - x2
    d.hop(x2, 1.95, w2, 1.75, fill=THE, vien=KE, bo=0.1)
    d.chu(x2 + 0.22, 2.03, w2 - 1.9, 0.5, "Báo nhầm", co=22, dam=True)
    d.nhan(W - ML - 0.18, 2.09, "MP", co=14, can="r")
    d.chu(x2 + 0.22, 2.6, w2 - 0.4, 1.0, ["6 phiên: 7,0%", "10 phiên: 5,5%"], co=20)
    d.hop(x2, 3.9, w2, 2.85, fill=THE, vien=KE, bo=0.1)
    d.chu(x2 + 0.22, 3.98, w2 - 1.9, 0.8, "Độ dài khối, phát hiện ở +30%", co=20, dam=True)
    d.nhan(W - ML - 0.18, 4.04, "MP", co=14, can="r")
    d.chu(x2 + 0.22, 4.75, w2 - 0.4, 0.4, "bản nộp, 3 phiên", co=18, mau=MUC_2, than=False)
    for i, (ten, v) in enumerate([("5 phút", 56), ("10 phút", 48.5), ("15 phút", 42)]):
        y = 5.25 + i * 0.45
        d.chu(x2 + 0.22, y - 0.04, 1.3, 0.42, ten, co=20, than=False, kiem=False)
        bw = v / 56 * (w2 - 2.9)
        d.hop(x2 + 1.5, y + 0.07, bw, 0.26, fill=XANH_THANH if i == 0 else XAM_THANH)
        d.chu(x2 + 1.56 + bw, y - 0.04, 1.2, 0.42, f"{v:g}%".replace(".", ","), co=20, dam=i == 0,
              than=False, kiem=False)  # fmt: skip
    d.chan("Dự phòng D2")
    d.ghi_chu(f"[{GHI_CHU_DU_PHONG['D2'][0]} · dự phòng]\n\n{GHI_CHU_DU_PHONG['D2'][1]}")


def d3(d: Deck):
    dau_du_phong(d, "D3", "Chạy lại tại chỗ: khớp với bản đã nộp",
                 "Thể lệ Điều 8.3: kết quả phải chạy lại được khi BGK yêu cầu. Chạy trên laptop A.")
    d.hop(ML, 1.95, CW, 1.35, fill="1B1D27", bo=0.1)
    d.chu(ML + 0.25, 1.95, CW - 0.4, 1.35, [
        [("cd thuc-nghiem", {"mau": "C9CCD6"})],
        [("python lift_ao_sim.py --reps 200 --dml-reps 100 --out ket-qua-chay-lai", {"mau": "FFFFFF"})],
    ], co=20, phong=PHONG_MONO, neo="m", kiem=False)  # fmt: skip
    d.nhan(W - ML, 3.42, "MP", co=14, can="r")
    d.chu(ML, 3.4, CW - 2.0, 0.5, "hạt giống 20261206 · 200 lần lặp (học máy kép 100) · 3 phiên × 120 phút", co=20,
          mau=MUC_2)  # fmt: skip
    d.chu(ML, 4.15, CW, 2.75, [
        [("Đã chạy lại ngày 11/12: ", {"dam": True}),
         ("hai bảng tổng hợp khớp mọi chữ số hiển thị (sai khác dưới 10⁻¹³).", {})],
        [("Thời gian: ", {"dam": True}), ("4 đến 10 phút tuỳ máy; chạy sẵn một lần trước giờ chấm.", {})],
        [("Mở sẵn để đối chiếu: ", {"dam": True}), ("ket-qua/quan-sat-tong-hop.csv, switchback-tong-hop.csv", {})],
        [("Hình kết quả trong báo cáo ", {"dam": True}), ("vẽ từ các tệp này (ve_hinh.py).", {})],
    ], co=22, cach=8)  # fmt: skip
    d.chan("Dự phòng D3")
    d.ghi_chu(f"[{GHI_CHU_DU_PHONG['D3'][0]} · dự phòng]\n\n{GHI_CHU_DU_PHONG['D3'][1]}")


# --- Cổng kiểm -----------------------------------------------------------------------------------
def tuong_phan(a: str, b: str) -> float:
    def L(h):
        c = [int(h[i: i + 2], 16) / 255 for i in (0, 2, 4)]
        c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

    la, lb = sorted([L(a), L(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def kiem() -> None:
    for chu, nen in [(MUC, NEN), (MUC_2, NEN), (MUC_2, THE), (TIM_DAM, NEN), (TIM_DAM, TIM_NEN), (DO, NEN),
                     (DO, DO_NEN), (XANH, THE), (XANH, XANH_NEN), (VANG, VANG_NEN), (MUC_2, XAM_NEN),
                     (MUC, XAM_NEN), (THE, TIM_DAM)]:  # fmt: skip
        if tuong_phan(chu, nen) < 4.5:
            LOI_KIEM.append(f"tương phản {chu}/{nen} = {tuong_phan(chu, nen):.2f} < 4,5")
    cho_phep = SO_ON_TAP | SO_KHONG_PHAI_DU_LIEU
    mau_cam = doc_tu_cam()

    def quet(ten: str, chu: str) -> None:
        for m in mau_cam:
            if re.search(m, chu, re.I):
                LOI_KIEM.append(f"{ten}: khớp mẫu cấm {m!r}")

    for so, ds in CHU_SLIDE.items():
        quet(f"slide {so}", " ".join(ds))
        chu = " ".join(ds)
        if "—" in chu:
            LOI_KIEM.append(f"slide {so}: có dấu —")
        for t in TU_CAM:
            if t.lower() in chu.lower():
                LOI_KIEM.append(f"slide {so}: từ cấm {t!r}")
        for sai, dung in CHINH_TA.items():
            if re.search(rf"\b{sai}\b", chu, re.I):
                LOI_KIEM.append(f"slide {so}: chính tả {sai!r} -> {dung!r}")
        bo_url = re.sub(r"\S*(github|AISC2026|lift_ao_sim|ket-qua|--\w)\S*", " ", chu)
        for m in re.finditer(r"(?<![\w])\d[\d.,/]*\d|(?<![\w])\d", bo_url):
            t = m.group(0).rstrip(".,")
            if t not in cho_phep:
                LOI_KIEM.append(f"slide {so}: số {t!r} không có trong danh sách cho phép")
    for so, (_, _, loi) in LOI.items():
        if "—" in loi:
            LOI_KIEM.append(f"lời nói slide {so}: có dấu —")
        for t in TU_CAM:
            if t.lower() in loi.lower():
                LOI_KIEM.append(f"lời nói slide {so}: từ cấm {t!r}")
        quet(f"lời nói slide {so}", loi)
    for ma, (_, ghi) in GHI_CHU_DU_PHONG.items():
        quet(f"ghi chú {ma}", ghi)
    tong = tong_giay()
    if not 280 <= tong <= 300:
        LOI_KIEM.append(f"tổng thời lượng {tong:.0f} giây ngoài khoảng 280–300")


def tong_giay() -> float:
    doi = sum(1 for i in range(2, N_CHINH + 1) if LOI[i][0] != LOI[i - 1][0])
    return sum(giay(i) for i in LOI) + doi * NGHI_DOI_NGUOI


def mmss(s: float) -> str:
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def viet_loi_noi() -> None:
    dong = [
        "# Lời nói 5 phút · Vòng loại HUIT DSC 2026 · Fprinciples",
        "",
        "Buổi chấm 13:30 thứ Bảy 12/12/2026, Hội trường C, nhóm STT 18/30. Trình bày slide 5 phút, sau đó BGK hỏi đáp.",
        "Tệp này do `dung_slide.py` sinh ra từ cùng nguồn với ghi chú người nói trong PPTX: sửa lời trong tệp đó rồi chạy lại.",
        "",
        f"Thời lượng ước theo {TOC_DO} âm tiết/phút (số đọc thành chữ khi đếm), cộng {NGHI_DOI_NGUOI} giây mỗi lần đổi người nói.",
        "",
        "| Slide | Nội dung | Người nói | Âm tiết | Thời lượng | Mốc |",
        "|---|---|---|---|---|---|",
    ]
    t = 0.0
    for i in range(1, N_CHINH + 1):
        nguoi, nhan, loi = LOI[i]
        if i > 1 and nguoi != LOI[i - 1][0]:
            t += NGHI_DOI_NGUOI
        g = giay(i)
        dong.append(f"| {i} | {nhan} | {nguoi} | {so_am_tiet(loi)} | {round(g)} giây | {mmss(t)}–{mmss(t + g)} |")
        t += g
    dong += ["", f"**Tổng: {mmss(t)}** (mục tiêu 4:40 đến 5:00).", ""]
    bat_dau = {}
    t2 = 0.0
    for i in range(1, N_CHINH + 1):
        if i > 1 and LOI[i][0] != LOI[i - 1][0]:
            t2 += NGHI_DOI_NGUOI
        bat_dau[i] = t2
        t2 += giay(i)
    doi = sum(1 for i in range(2, N_CHINH + 1) if LOI[i][0] != LOI[i - 1][0])
    cat = [(4, "Nhóm so sáu cách đo, từ bảng điều khiển đến học máy kép."), (5, ", gấp đôi H1 là 16")]
    for so, cau in cat:
        assert cau in LOI[so][2], cau
    giay_cat = sum(so_am_tiet(c) for _, c in cat) / TOC_DO * 60
    dong += [
        f"Phân vai (đổi người nói {doi} lần): Minh mở đầu (slide 1–2) và kết (slide 8–9); Luân dữ liệu (slide 3); "
        "Hiếu phương pháp và kết quả (slide 4–6); Tiến sản phẩm (slide 7).",
        "",
        f"Mốc ra hiệu (Tiến giữ đồng hồ khi Hiếu nói, Luân giữ khi Tiến nói): sang slide 5 lúc {mmss(bat_dau[5])}, "
        f"sang slide 8 lúc {mmss(bat_dau[8])}. Trễ quá 10 giây ở một trong hai mốc thì người đang nói dùng luật cắt "
        "bên dưới. Tập theo đồng hồ, dừng ở 4 phút 50 giây (ON-TAP mục 1).",
        "",
        "Quy tắc nói: số đọc đúng như trên slide, kèm nhãn khi được hỏi (MÔ PHỎNG, THẬT, QUAN SÁT · ghim giả lập). "
        f"Luật cắt khẩn cấp (tiết kiệm khoảng {round(giay_cat)} giây): slide 4 bỏ câu \"{cat[0][1]}\" (đã có trên "
        f"slide); slide 5 bỏ vế \"{cat[1][1].lstrip(', ')}\". Không cắt câu \"trong mô phỏng\" ở slide 4, 5 và 6, "
        "không cắt slide 8: hạn chế phải được nói thẳng.",
        "",
    ]
    t = 0.0
    for i in range(1, N_CHINH + 1):
        nguoi, nhan, loi = LOI[i]
        if i > 1 and nguoi != LOI[i - 1][0]:
            t += NGHI_DOI_NGUOI
        g = giay(i)
        dong += [f"## Slide {i} · {nhan} · {nguoi} · {round(g)} giây ({mmss(t)}–{mmss(t + g)})", "", loi, ""]
        t += g
    dong += ["## Slide dự phòng (sau slide cảm ơn, chỉ mở khi được hỏi)", ""]
    for ma, (nguoi, ghi) in GHI_CHU_DU_PHONG.items():
        dong += [f"### {ma} · {nguoi}", "", ghi, ""]
    RA_LOI.write_text("\n".join(dong), encoding="utf-8")


def main() -> int:
    HINH.mkdir(exist_ok=True)
    p_ban, p_dan, p_qr = anh_ban_dieu_khien(), anh_man_nguoi_dan(), anh_qr()
    d = Deck()
    s1(d)
    s2(d)
    s3(d)
    s4(d)
    s5(d)
    s6(d)
    s7(d, p_ban, p_dan)
    s8(d)
    s9(d, p_qr)
    d1(d)
    d2(d)
    d3(d)
    d.prs.save(RA)
    viet_loi_noi()
    kiem()
    print(f"Đã lưu {RA.name} ({d.so} slide) và {RA_LOI.name}; tổng lời nói {mmss(tong_giay())}")
    for i in LOI:
        print(f"  slide {i}: {LOI[i][0]:5s} {so_am_tiet(LOI[i][2]):4d} âm tiết  {giay(i):5.1f} giây")
    if LOI_KIEM:
        print(f"\n{len(LOI_KIEM)} lỗi cổng kiểm:")
        for x in LOI_KIEM:
            print("  -", x)
        return 1
    print("Cổng kiểm: 0 lỗi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
