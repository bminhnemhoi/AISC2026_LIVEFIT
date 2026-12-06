"""Hàm tiện ích chèn nội dung vào file mẫu báo cáo HUIT (giữ nguyên style của BTC)."""
from __future__ import annotations

import copy
import re

from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from docx.table import Table
from docx.text.paragraph import Paragraph


class Writer:
    """Chèn đoạn/bảng/hình vào trước một phần tử neo (anchor) trong body."""

    def __init__(self, doc, anchor):
        self.doc = doc
        self.anchor = anchor
        self.n_fig = 0
        self.n_tab = 0

    # ------------------------------------------------------------------ cơ bản
    def _new_p(self, style=None):
        p = OxmlElement("w:p")
        self.anchor.addprevious(p)
        para = Paragraph(p, self.doc._body)
        if style:
            para.style = self.doc.styles[style]
        return para

    def _runs(self, para, text, size=None):
        """**đậm**, *nghiêng*; giữ phần còn lại thường."""
        for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
            if not tok:
                continue
            if tok.startswith("**"):
                r = para.add_run(tok[2:-2]); r.bold = True
            elif tok.startswith("*"):
                r = para.add_run(tok[1:-1]); r.italic = True
            else:
                r = para.add_run(tok)
            if size:
                r.font.size = Pt(size)
        return para

    def h1(self, t):
        return self._runs(self._new_p("Heading 1"), t)

    def h2(self, t):
        return self._runs(self._new_p("Heading 2"), t)

    def h3(self, t):
        return self._runs(self._new_p("Heading 3"), t)

    def h4(self, t):
        return self._runs(self._new_p("Heading 4"), t)

    def p(self, t, align=None, indent=True):
        para = self._runs(self._new_p("Normal"), t)
        if align == "center":
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if not indent:
            para.paragraph_format.first_line_indent = Cm(0)
        return para

    def bullets(self, items, sym="–"):
        for it in items:
            para = self._runs(self._new_p("Normal"), f"{sym} {it}")
            para.paragraph_format.first_line_indent = Cm(-0.5)
            para.paragraph_format.left_indent = Cm(1.27)
            para.paragraph_format.space_after = Pt(2)

    def numbered(self, items):
        for i, it in enumerate(items, 1):
            para = self._runs(self._new_p("Normal"), f"({i}) {it}")
            para.paragraph_format.first_line_indent = Cm(-0.7)
            para.paragraph_format.left_indent = Cm(1.27)
            para.paragraph_format.space_after = Pt(2)

    def eq(self, t, label=None):
        """Công thức dạng văn bản, căn giữa, kèm số hiệu."""
        para = self._new_p("Normal")
        para.paragraph_format.first_line_indent = Cm(0)
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = para.add_run(t); r.italic = True; r.font.name = "Cambria Math"
        if label:
            para.add_run(f"        ({label})")
        return para

    def code(self, lines):
        for ln in lines:
            para = self._new_p("Normal")
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.left_indent = Cm(1)
            para.paragraph_format.space_after = Pt(0)
            para.paragraph_format.line_spacing = 1.0
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = para.add_run(ln); r.font.name = "Consolas"; r.font.size = Pt(10.5)
            r._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")

    def page_break(self):
        para = self._new_p()
        r = para.add_run()
        br = OxmlElement("w:br"); br.set(qn("w:type"), "page")
        r._element.append(br)

    # ------------------------------------------------------------------ field
    def _field(self, para, instr, placeholder=""):
        r1 = para.add_run(); f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); r1._element.append(f1)
        r2 = para.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "; r2._element.append(it)
        r3 = para.add_run(); f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "separate"); r3._element.append(f3)
        para.add_run(placeholder)
        r5 = para.add_run(); f5 = OxmlElement("w:fldChar"); f5.set(qn("w:fldCharType"), "end"); r5._element.append(f5)

    def toc(self, instr):
        para = self._new_p("Normal")
        para.paragraph_format.first_line_indent = Cm(0)
        self._field(para, instr, "[Bấm F9 để cập nhật]")

    def _caption(self, kind, text):
        para = self._new_p("Caption")
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.first_line_indent = Cm(0)
        para.add_run(f"{kind} ")
        n = self.n_fig if kind == "Hình" else self.n_tab
        self._field(para, f"SEQ {kind} \\* ARABIC", str(n))
        para.add_run(f". {text}")
        return para

    # ------------------------------------------------------------------ hình, bảng
    def figure(self, path, caption, width_cm=15.5, source=None):
        para = self._new_p("Normal")
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.first_line_indent = Cm(0)
        para.paragraph_format.keep_with_next = True
        para.add_run().add_picture(str(path), width=Cm(width_cm))
        self.n_fig += 1
        self._caption("Hình", caption)
        if source:
            s = self._new_p("Normal"); s.alignment = WD_ALIGN_PARAGRAPH.CENTER
            s.paragraph_format.first_line_indent = Cm(0)
            r = s.add_run(f"Nguồn: {source}"); r.italic = True; r.font.size = Pt(11)
        return self.n_fig

    def table(self, header, rows, caption, widths=None, font=11, source=None, bold_first_col=False):
        self.n_tab += 1
        cap = self._caption("Bảng", caption)
        cap.paragraph_format.keep_with_next = True
        tbl = self.doc.add_table(rows=1 + len(rows), cols=len(header))
        tbl.style = self.doc.styles["Table Grid"]
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        self.anchor.addprevious(tbl._tbl)
        for j, h in enumerate(header):
            c = tbl.rows[0].cells[j]
            self._cell(c, h, font, bold=True, center=True)
            sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), "D9E2F3")
            c._tc.get_or_add_tcPr().append(sh)
        # lặp tiêu đề khi sang trang
        trPr = tbl.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
        for i, row in enumerate(rows, 1):
            for j, v in enumerate(row):
                self._cell(tbl.rows[i].cells[j], str(v), font, bold=(bold_first_col and j == 0),
                           center=(j > 0 and len(str(v)) < 14))
        if widths:
            for row in tbl.rows:
                for j, w in enumerate(widths):
                    row.cells[j].width = Cm(w)
        if source:
            s = self._new_p("Normal"); s.alignment = WD_ALIGN_PARAGRAPH.CENTER
            s.paragraph_format.first_line_indent = Cm(0)
            r = s.add_run(f"Nguồn: {source}"); r.italic = True; r.font.size = Pt(11)
        else:
            sp = self._new_p("Normal"); sp.paragraph_format.space_after = Pt(0)
        return tbl

    def _cell(self, cell, text, size, bold=False, center=False):
        para = cell.paragraphs[0]
        para.paragraph_format.first_line_indent = Cm(0)
        para.paragraph_format.space_after = Pt(0)
        para.paragraph_format.line_spacing = 1.1
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
        self._runs(para, text, size=size)
        if bold:
            for r in para.runs:
                r.bold = True


def set_cover_run(par, idx, text):
    par.runs[idx].text = text


def remove(el):
    el.getparent().remove(el)
