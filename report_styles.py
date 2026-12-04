"""
Generates the complete, formal Adamas University Minor Project Report
for the 6th Semester B.Tech CSE (2023 - 2027) on Cardiovascular Disease Prediction.
Strictly complies with the Adamas University report template and academic standards.
"""

import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import pymupdf

# Register Calibri and Arial fonts from Windows Fonts
font_body = 'Helvetica'
font_body_bold = 'Helvetica-Bold'
font_body_italic = 'Helvetica-Oblique'
font_head_bold = 'Helvetica-Bold'

if os.path.exists('C:/Windows/Fonts/calibri.ttf'):
    try:
        pdfmetrics.registerFont(TTFont('Calibri', 'C:/Windows/Fonts/calibri.ttf'))
        pdfmetrics.registerFont(TTFont('Calibri-Bold', 'C:/Windows/Fonts/calibrib.ttf'))
        pdfmetrics.registerFont(TTFont('Calibri-Italic', 'C:/Windows/Fonts/calibrii.ttf'))
        font_body = 'Calibri'
        font_body_bold = 'Calibri-Bold'
        font_body_italic = 'Calibri-Italic'
    except Exception:
        pass

if os.path.exists('C:/Windows/Fonts/arialbd.ttf'):
    try:
        pdfmetrics.registerFont(TTFont('Arial-Bold', 'C:/Windows/Fonts/arialbd.ttf'))
        font_head_bold = 'Arial-Bold'
    except Exception:
        pass

class AdamasReportCanvas(canvas.Canvas):
    """
    Canvas that adds the exact Adamas University page number formatting
    at the bottom right corner of each page: '1', '2', '3'...
    matching the original college report format.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number()
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self):
        self.saveState()
        self.setFont(font_body, 12)
        self.setFillColor(colors.HexColor("#1A1416"))
        
        # In the Adamas report, page number is printed as a simple number
        # at the bottom right corner (x=550, y=36)
        page_str = str(self._pageNumber)
        self.drawRightString(8.5 * inch - 45, 36, page_str)
        self.restoreState()


def get_report_styles():
    styles = getSampleStyleSheet()

    INK = colors.HexColor("#111111")
    MUTED = colors.HexColor("#333333")

    custom_styles = {
        'CoverTitle': ParagraphStyle(
            'CoverTitle',
            fontName=font_head_bold,
            fontSize=16,
            leading=21,
            alignment=1, # Center
            textColor=INK
        ),
        'CoverSub': ParagraphStyle(
            'CoverSub',
            fontName=font_body,
            fontSize=11,
            leading=15,
            alignment=1, # Center
            textColor=INK
        ),
        'CoverSuper': ParagraphStyle(
            'CoverSuper',
            fontName=font_head_bold,
            fontSize=13,
            leading=17,
            alignment=1,
            textColor=INK
        ),
        'CoverDept': ParagraphStyle(
            'CoverDept',
            fontName=font_head_bold,
            fontSize=11,
            leading=15,
            alignment=1,
            textColor=INK
        ),
        'ChapterTitle': ParagraphStyle(
            'ChapterTitle',
            fontName=font_head_bold,
            fontSize=15,
            leading=19,
            alignment=1, # Center
            spaceAfter=14,
            textColor=INK
        ),
        'ChapterTitleLeft': ParagraphStyle(
            'ChapterTitleLeft',
            fontName=font_head_bold,
            fontSize=14,
            leading=18,
            alignment=0, # Left
            spaceAfter=12,
            textColor=INK
        ),
        'SectionHead': ParagraphStyle(
            'SectionHead',
            fontName=font_body_bold,
            fontSize=12,
            leading=15.5,
            spaceBefore=8,
            spaceAfter=4,
            textColor=INK
        ),
        'SubSectionHead': ParagraphStyle(
            'SubSectionHead',
            fontName=font_body_bold,
            fontSize=10.5,
            leading=13.5,
            spaceBefore=6,
            spaceAfter=3,
            textColor=INK
        ),
        'Body': ParagraphStyle(
            'Body',
            fontName=font_body,
            fontSize=10,
            leading=13.5,
            alignment=4, # Justified
            spaceAfter=6,
            textColor=INK
        ),
        'BodyLeft': ParagraphStyle(
            'BodyLeft',
            fontName=font_body,
            fontSize=10,
            leading=13.5,
            alignment=0, # Left
            spaceAfter=6,
            textColor=INK
        ),
        'BodyBullet': ParagraphStyle(
            'BodyBullet',
            fontName=font_body,
            fontSize=10,
            leading=13.5,
            leftIndent=15,
            spaceAfter=3,
            textColor=INK
        ),
        'FigCaption': ParagraphStyle(
            'FigCaption',
            fontName=font_body_italic,
            fontSize=9,
            leading=11.5,
            alignment=1, # Center
            spaceBefore=4,
            spaceAfter=8,
            textColor=INK
        ),
        'TOC_Header': ParagraphStyle(
            'TOC_Header',
            fontName=font_body_bold,
            fontSize=8.5,
            leading=10.5,
            textColor=INK
        ),
        'TOC_Cell': ParagraphStyle(
            'TOC_Cell',
            fontName=font_body,
            fontSize=7.8,
            leading=9.5,
            textColor=INK
        ),
        'TOC_CellBold': ParagraphStyle(
            'TOC_CellBold',
            fontName=font_body_bold,
            fontSize=7.8,
            leading=9.5,
            textColor=INK
        ),
        'TableHead': ParagraphStyle(
            'TableHead',
            fontName=font_body_bold,
            fontSize=8.5,
            leading=10.5,
            textColor=INK,
            alignment=1
        ),
        'TableCell': ParagraphStyle(
            'TableCell',
            fontName=font_body,
            fontSize=8,
            leading=10,
            textColor=INK
        ),
        'TableCellCenter': ParagraphStyle(
            'TableCellCenter',
            fontName=font_body,
            fontSize=8,
            leading=10,
            textColor=INK,
            alignment=1
        ),
        'TableCellBold': ParagraphStyle(
            'TableCellBold',
            fontName=font_body_bold,
            fontSize=8,
            leading=10,
            textColor=INK
        ),
        'RefText': ParagraphStyle(
            'RefText',
            fontName=font_body,
            fontSize=8.5,
            leading=11.5,
            leftIndent=22,
            firstLineIndent=-22,
            spaceAfter=5,
            textColor=INK
        )
    }

    for name, style in custom_styles.items():
        if name in styles.byName:
            styles.byName[name] = style
        else:
            styles.add(style)
    return styles
