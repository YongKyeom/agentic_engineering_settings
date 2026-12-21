# /// script
# requires-python = ">=3.10"
# dependencies = ["python-pptx==1.0.2"]
# ///
"""Build a widescreen comparison brief or editable system diagrams."""

from argparse import ArgumentParser
import json
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt


FONT = "Pretendard"
MONO = "Courier New"
WHITE = "FFFFFF"
INK = "18212B"
MUTED = "4C5A68"
NAVY = "243B55"
SLATE = "445E78"
TEAL = "356C66"
HEADER = "EDF1F4"
TEAL_TINT = "EAF3F1"
RULE = "C9D2D7"
STRONG_RULE = "8F9DA6"
PANEL = "F4F6F6"
SLIDE_WIDTH = 13 + 1 / 3
LEFT = 0.62
WIDTH = SLIDE_WIDTH - 2 * LEFT
TYPE = {
    "title": 24,
    "section": 12,
    "lead": 14,
    "heading": 16,
    "body": 14,
    "detail": 12,
    "table_header": 12,
    "table_body": 14,
    "table_total": 16,
    "source": 10,
}


def style(paragraph, value, size, color=INK, bold=False, font=FONT):
    run = paragraph.add_run()
    run.text = value
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)


def box(slide, name, x, y, w, h):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    shape.name = name
    frame = shape.text_frame
    frame.margin_left = frame.margin_right = Pt(0)
    frame.margin_top = frame.margin_bottom = Pt(0)
    frame.word_wrap = True
    return frame


def text(slide, name, value, x, y, w, h, size=TYPE["body"], color=INK, bold=False, align=PP_ALIGN.LEFT):
    frame = box(slide, name, x, y, w, h)
    for index, line in enumerate(value.split("\n")):
        paragraph = frame.add_paragraph() if index else frame.paragraphs[0]
        paragraph.alignment = align
        paragraph.space_after = Pt(0)
        paragraph.line_spacing = Pt(size * 1.29)
        style(paragraph, line, size, color, bold)


def remove_theme_effects(shape):
    # Default Office effects add drop shadows to rectangles and connectors.
    shape_style = shape._element.find(qn("p:style"))
    if shape_style is not None:
        shape._element.remove(shape_style)


def block(slide, name, x, y, w, h, color):
    shape = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.name = name
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string(color)
    shape.line.fill.background()
    remove_theme_effects(shape)


def line(slide, x, y, w, color=RULE):
    block(slide, "구분선", x, y, w, 0.008, color)


def page(deck, number, section, title, lead, footer="기술 검토 예시  /  가상 데이터"):
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor.from_string(WHITE)
    block(slide, "상단 색상선", 0, 0, SLIDE_WIDTH, 0.065, NAVY)
    text(slide, "분류", section, LEFT, 0.34, WIDTH, 0.29, TYPE["section"], TEAL, True)
    text(slide, "판단 제목", title, LEFT, 0.74, WIDTH, 0.49, TYPE["title"], INK, True)
    text(slide, "부제", lead, LEFT, 1.27, WIDTH, 0.32, TYPE["lead"], MUTED)
    line(slide, LEFT, 1.70, WIDTH)
    line(slide, LEFT, 7.04, WIDTH)
    text(slide, "사례 표시", footer, LEFT, 7.17, 8, 0.23, TYPE["source"], MUTED)
    text(slide, "페이지", str(number), LEFT + WIDTH - 0.53, 7.17, 0.53, 0.23,
         TYPE["source"], MUTED, align=PP_ALIGN.RIGHT)
    return slide


def cell_style(cell, value, size, bold, color, align, background):
    cell.fill.solid()
    cell.fill.fore_color.rgb = RGBColor.from_string(background)
    cell.margin_top = cell.margin_bottom = Pt(0)
    cell.margin_left = cell.margin_right = Pt(5)
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    paragraph = cell.text_frame.paragraphs[0]
    paragraph.alignment = align
    paragraph.space_before = paragraph.space_after = Pt(0)
    style(paragraph, value, size, color, bold)


def cell_rule(cell, edge, color=RULE, weight=0.5):
    # python-pptx does not expose editable table borders. Keep the line with the cell.
    line_element = OxmlElement(f"a:{edge}")
    line_element.set("w", str(Pt(weight).emu))
    fill = OxmlElement("a:solidFill")
    rgb = OxmlElement("a:srgbClr")
    rgb.set("val", color)
    fill.append(rgb)
    line_element.append(fill)
    cell._tc.get_or_add_tcPr().insert(0, line_element)


def native_table(slide, name, x, y, widths, heights):
    shape = slide.shapes.add_table(
        len(heights), len(widths), Inches(x), Inches(y), Inches(sum(widths)), Inches(sum(heights))
    )
    shape.name = name
    table = shape.table
    table.first_row = table.horz_banding = False
    table._tbl.tblPr.find(qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    for column, width in zip(table.columns, widths):
        column.width = Inches(width)
    for row, height in zip(table.rows, heights):
        row.height = Inches(height)
    return table


def comparison_table(slide, x):
    rows = [
        ("평가 대상", "", "기준 조건", "개선 조건", ""),
        ("질문군", "문항 수", "기존 방식", "규칙만 적용", "규칙 + 검증"),
        ("입출고 이력", "30", "19", "22", "25"),
        ("구역별 재고", "24", "18", "19", "20"),
        ("실사 기록", "18", "11", "13", "15"),
        ("합계", "72", "48", "54", "60"),
    ]
    table = native_table(slide, "조건별 정답 수 표", x, 2.28,
                         (2.33, 1.23, 1.64, 1.64, 1.64), (0.38, 0.43, 0.42, 0.42, 0.42, 0.50))
    table.cell(0, 0).merge(table.cell(0, 1))
    table.cell(0, 3).merge(table.cell(0, 4))
    for row_index, row in enumerate(rows):
        for col_index, value in enumerate(row):
            cell = table.cell(row_index, col_index)
            is_header = row_index < 2
            is_total = row_index == len(rows) - 1
            is_key = (is_total and col_index == 4)
            background = HEADER if row_index == 0 else WHITE
            color = TEAL if is_key else INK
            align = PP_ALIGN.CENTER if is_header else PP_ALIGN.LEFT if col_index == 0 else PP_ALIGN.RIGHT
            size = TYPE["table_header"] if is_header else TYPE["table_total"] if is_total else TYPE["table_body"]
            cell_style(cell, value, size, is_header or is_total, color, align, background)
            if 1 <= row_index < len(rows) - 1:
                cell_rule(cell, "lnB", STRONG_RULE if row_index in (1, 4) else RULE)
            if row_index == 0:
                if col_index in (0, 2):
                    cell_rule(cell, "lnR", RULE, 0.65)
            elif col_index < len(row) - 1:
                cell_rule(cell, "lnR", RULE, 0.65 if col_index in (1, 2) else 0.4)


def status(deck):
    slide = page(deck, 1, "진척 현황", "범위 해석과 형식 검증으로 정답이 12건 늘었다",
                 "같은 가상 질문 72개에서 조회 결과가 기대 결과와 일치한 경우를 정답으로 집계했습니다.")
    table_left = LEFT + WIDTH - 8.48
    text(slide, "변경안 제목", "변경한 조건", LEFT, 1.94, 3.15, 0.33, TYPE["heading"], INK, True)
    line(slide, LEFT, 2.38, 3.15, STRONG_RULE)
    text(slide, "범위 규칙 표제", "범위 해석", LEFT, 2.59, 3.15, 0.31, TYPE["body"], TEAL, True)
    text(slide, "범위 규칙 설명", "질문에 적힌 기간과 구역을\n검색 조건에 반영합니다.",
         LEFT, 2.97, 3.15, 0.59, TYPE["body"])
    line(slide, LEFT, 3.73, 3.15)
    text(slide, "형식 검증 표제", "형식 검증", LEFT, 3.92, 3.15, 0.31, TYPE["body"], TEAL, True)
    text(slide, "형식 검증 설명", "실행 전에 응답에 필요한\n출력 필드가 있는지 확인합니다.",
         LEFT, 4.30, 3.17, 0.59, TYPE["body"])
    text(slide, "표 제목", "질문군별 정답 수", table_left, 1.94, 8.48, 0.33, TYPE["heading"], INK, True)
    comparison_table(slide, table_left)
    text(slide, "단계별 차이", "범위 해석 규칙으로 6건, 형식 검증을 추가한 뒤 6건이 더 맞았습니다.",
         table_left, 5.01, 8.48, 0.30, TYPE["detail"], MUTED)
    line(slide, LEFT, 5.44, WIDTH, STRONG_RULE)
    text(slide, "진행 항목 제목", "작업별 다음 단계", LEFT, 5.61, WIDTH, 0.34, TYPE["heading"], INK, True)
    lanes = (
        ("범위 해석", "적용 완료", "기간 경계 사례 추가"),
        ("형식 검증", "적용 완료", "자동 복구 결과 샘플링"),
        ("추가 평가", "검증 예정", "보류 질문으로 재시험"),
    )
    for index, (heading, state, next_step) in enumerate(lanes):
        x = LEFT + index * (WIDTH + 0.27) / 3
        text(slide, f"{heading} 제목", heading, x, 6.04, 1.42, 0.31, TYPE["body"], INK, True)
        text(slide, f"{heading} 상태", state, x + 1.50, 6.08, 2.14, 0.25, TYPE["section"],
             TEAL if index < 2 else MUTED)
        text(slide, f"{heading} 다음 단계", next_step, x, 6.49, 3.85, 0.31, TYPE["body"], INK)


def failure_table(slide):
    rows = (
        ("처리 결과", "진행 가능", "정보 필요", "합계"),
        ("추가 질문 요청", "9", "6", "15"),
        ("응답 형식 거부", "9", "0", "9"),
        ("합계", "18", "6", "24"),
    )
    table = native_table(slide, "실패 사례 교차 집계", LEFT, 2.70,
                         (2.06, 1.39, 1.35, 0.86), (0.41, 0.55, 0.55, 0.55))
    for row_index, row in enumerate(rows):
        for col_index, value in enumerate(row):
            cell = table.cell(row_index, col_index)
            is_header = row_index == 0
            is_total = row_index == 3
            background = HEADER if is_header else WHITE
            color = TEAL if is_total and col_index == 1 else INK
            align = PP_ALIGN.CENTER if is_header else PP_ALIGN.LEFT if col_index == 0 else PP_ALIGN.RIGHT
            size = TYPE["table_header"] if is_header else TYPE["table_total"] if is_total else TYPE["table_body"]
            cell_style(cell, value, size, is_header or is_total,
                       color, align, background)
            if not is_total:
                cell_rule(cell, "lnB", STRONG_RULE if row_index in (0, 2) else RULE)
            if col_index < len(row) - 1:
                cell_rule(cell, "lnR", RULE, 0.5)


def diagnosis(deck):
    slide = page(deck, 2, "실패 진단", "실패한 24건 중 18건은 추가 질문이 필요 없었다",
                 "시스템이 처리를 멈춘 이유와 원래 질문에 필요한 정보가 있었는지 함께 살펴봤습니다.")
    text(slide, "집계 제목", "실패 사례 교차 집계", LEFT, 2.02, 5.66, 0.36, TYPE["heading"], INK, True)
    text(slide, "집계 단위", "추가 정보가 필요한지 다시 검토한 결과 (건)", LEFT, 2.41, 5.66, 0.30, TYPE["detail"], MUTED)
    failure_table(slide)
    text(slide, "집계 해석", "‘진행 가능’은 원래 질문만으로도\n조회 조건을 정할 수 있었던 경우입니다.",
         LEFT, 4.93, 5.66, 0.63, TYPE["detail"], MUTED)

    x = LEFT + 6.24
    right_width = WIDTH - 6.24
    text(slide, "해석 제목", "18건은 왜 처리하지 못했나", x, 2.02,
         right_width, 0.36, TYPE["heading"], INK, True)
    for y, heading, detail, evidence in (
        (2.70, "불필요한 추가 질문", "질문에 기간과 구역이 적혀 있었지만\n시스템이 추가 정보를 요청했습니다.",
         "추가 질문을 요청한 15건 중 9건"),
        (4.18, "필수 필드 누락", "조회 조건은 충분했지만 응답에\n필수 필드가 빠져 실행이 멈췄습니다.",
         "응답 형식을 거부한 9건 모두 해당"),
    ):
        line(slide, x, y, right_width)
        text(slide, heading, heading, x, y + 0.13, right_width, 0.32, TYPE["body"], INK, True)
        text(slide, f"{heading} 설명", detail, x, y + 0.48, right_width, 0.58, TYPE["body"])
        text(slide, f"{heading} 근거", evidence, x, y + 1.11, right_width, 0.30, TYPE["detail"], TEAL, True)

    line(slide, LEFT, 6.13, WIDTH, STRONG_RULE)
    text(slide, "판단 라벨", "개선 방향", LEFT, 6.34, 1.10, 0.27, TYPE["section"], TEAL, True)
    text(slide, "최종 판단", "질문에 적힌 조건을 먼저 반영하고, 실행 전에 필수 필드를 확인합니다.",
         1.83, 6.30, WIDTH - 1.21, 0.35, TYPE["body"], INK, True)


CODE_LINE_PT = 23


def query_text(slide, name, x, y, width, lines):
    frame = box(slide, name, x, y, width, 1.70)
    frame.word_wrap = False
    for index, (value, color) in enumerate(lines):
        paragraph = frame.add_paragraph() if index else frame.paragraphs[0]
        paragraph.line_spacing = Pt(CODE_LINE_PT)
        paragraph.space_after = Pt(0)
        style(paragraph, value, TYPE["body"], color, color != INK, MONO)


def example(deck):
    slide = page(deck, 3, "질의 사례", "출고 필터와 중복 제거를 함께 적용한다",
                 "재고 이벤트 로그는 한 품목의 여러 입출고 기록을 각각 한 행에 저장합니다.")
    text(slide, "공통 입력 라벨", "공통 질문", LEFT, 2.07, 1.10, 0.28, TYPE["section"], TEAL, True)
    text(slide, "공통 질문", "“2027년 1월 8일 A구역에서 출고된 품목 ID는?”",
         1.83, 2.02, WIDTH - 1.21, 0.38, TYPE["heading"], INK, True)
    line(slide, LEFT, 2.59, WIDTH)
    shared = (
        ("FROM inventory_events", INK),
        ("WHERE event_day = '2027-01-08'", INK),
    )
    versions = (
        ("기준 질의", (("SELECT item_id", INK), *shared, ("  AND zone = 'A';", INK)),
         "입출고를 구분하지 않아\n입고 품목과 중복 ID가 남을 수 있습니다.", SLATE),
        ("개선 질의", (("SELECT DISTINCT item_id", TEAL), *shared,
                    ("  AND zone = 'A'", INK), ("  AND event_type = 'OUT';", TEAL)),
         "출고 로그를 먼저 고른 뒤\n품목 ID마다 한 번만 표시합니다.", TEAL),
    )
    gap = 0.44
    column = (WIDTH - gap) / 2
    for index, (heading, code, interpretation, color) in enumerate(versions):
        x = LEFT + index * (column + gap)
        block(slide, f"{heading} 헤더 배경", x, 2.81, column, 0.44, HEADER)
        text(slide, heading, heading, x, 2.89, column, 0.34, TYPE["body"], INK, True, PP_ALIGN.CENTER)
        block(slide, f"{heading} 코드 배경", x, 3.25, column, 2.04, PANEL)
        for line_index, (_, ink) in enumerate(code):
            if ink == TEAL:
                block(slide, f"변경 줄 {line_index + 1}", x + 0.11, 3.46 + line_index * CODE_LINE_PT / 72,
                      column - 0.22, 0.30, TEAL_TINT)
        query_text(slide, f"{heading} SQL", x + 0.20, 3.46, column - 0.40, code)
        text(slide, f"{heading} 영향 라벨", "결과 해석", x, 5.43, column, 0.30, TYPE["detail"], color, True)
        text(slide, f"{heading} 결과 해석", interpretation, x, 5.79, column, 0.60)
    line(slide, LEFT, 6.53, WIDTH, STRONG_RULE)
    text(slide, "검토 기준 라벨", "검증 기준", LEFT, 6.68, 1.15, 0.27, TYPE["section"], TEAL, True)
    text(slide, "검토 기준", "해당 날짜·구역의 출고 품목만 포함하며 각 ID는 한 번씩 나타납니다.",
         1.83, 6.68, WIDTH - 1.21, 0.29, TYPE["detail"], MUTED)


def timeline(deck):
    slide = page(deck, 4, "일정 비교", "검수 완료가 계획보다 2주 늦었다",
                 "시스템 개선 프로젝트의 작업별 계획과 실제 일정을 주 단위로 비교했습니다.")
    axis_left = LEFT + 1.60
    axis_width = WIDTH - 1.60
    axis_top = 2.93
    axis_bottom = 5.95

    def position(week):
        return axis_left + week * axis_width / 10

    block(slide, "계획 완료 후 초과 구간", position(8), axis_top,
          position(10) - position(8), axis_bottom - axis_top, TEAL_TINT)
    text(slide, "기간 표제", "작업별 일정 (WBS)", LEFT, 2.10, 7, 0.38, TYPE["heading"], INK, True)
    text(slide, "초과 기간", "2주 지연", position(8), 2.14, position(10) - position(8), 0.35,
         TYPE["detail"], TEAL, True, PP_ALIGN.CENTER)
    for week in range(11):
        block(slide, f"{week + 1}주차 경계", position(week), axis_top, 0.009, axis_bottom - axis_top,
              STRONG_RULE if week == 8 else RULE)
        if week < 10:
            text(slide, f"{week + 1}주차 라벨", f"{week + 1}주차", position(week), 2.53,
                 axis_width / 10, 0.30, TYPE["section"], MUTED, align=PP_ALIGN.CENTER)
    line(slide, axis_left, axis_top, axis_width, STRONG_RULE)
    line(slide, axis_left, axis_bottom, axis_width)
    text(slide, "계획 라벨", "계획", LEFT, 3.62, 1.50, 0.36, TYPE["body"], INK, True)
    text(slide, "실제 라벨", "실제", LEFT, 4.94, 1.50, 0.36, TYPE["body"], INK, True)
    for label, start, end, y, color, ink in (
        ("자료 정리", 0, 2, 3.50, HEADER, INK),
        ("구현", 2, 6, 3.50, "DEE6EB", INK),
        ("검수", 6, 8, 3.50, HEADER, INK),
        ("자료 정리", 0, 2, 4.82, SLATE, WHITE),
        ("구현", 2, 7, 4.82, NAVY, WHITE),
        ("검수", 7, 10, 4.82, TEAL, WHITE),
    ):
        width = position(end) - position(start)
        block(slide, f"{label} 기간", position(start) + 0.025, y, width - 0.05, 0.60, color)
        text(slide, label, label, position(start) + 0.12, y + 0.135, width - 0.24, 0.34,
             TYPE["body"], ink, True, PP_ALIGN.CENTER)
    text(slide, "일정 차이", "계획 8주 · 실제 10주. 구현과 검수가 각각 1주씩 길어졌습니다.",
         axis_left, 6.15, axis_width, 0.38, TYPE["detail"], MUTED)


def component(slide, label, x, y, width, detail="", *, primary=False, store=False):
    """Keep both lines inside the same editable node when it moves."""
    height = 0.87 if detail else 0.59
    kind = MSO_AUTO_SHAPE_TYPE.CAN if store else MSO_AUTO_SHAPE_TYPE.RECTANGLE
    shape = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(width), Inches(height))
    shape.name = label
    remove_theme_effects(shape)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string(TEAL_TINT if primary else WHITE)
    shape.line.color.rgb = RGBColor.from_string(TEAL if primary else STRONG_RULE)
    shape.line.width = Pt(1.5 if primary else 0.85)
    frame = shape.text_frame
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_top = frame.margin_bottom = Pt(0)
    frame.margin_left = frame.margin_right = Pt(2)
    frame.word_wrap = False
    heading = frame.paragraphs[0]
    heading.alignment = PP_ALIGN.CENTER
    style(heading, label, TYPE["body"], TEAL if primary else NAVY, True)
    if detail:
        heading.space_after = Pt(3)
        note = frame.add_paragraph()
        note.alignment = PP_ALIGN.CENTER
        style(note, detail, TYPE["detail"], MUTED)
    return shape


def arrow(slide, label, x1, y1, x2, y2, color=SLATE, *, dashed=False, end=True):
    connector = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    connector.name = label
    remove_theme_effects(connector)
    connector.line.color.rgb = RGBColor.from_string(color)
    connector.line.width = Pt(1.5 if end else 1.1)
    stroke = connector._element.spPr.get_or_add_ln()
    if dashed:
        dash = OxmlElement("a:prstDash")
        dash.set("val", "dash")
        stroke.append(dash)
    if end:
        tip = OxmlElement("a:tailEnd")
        tip.set("type", "triangle")
        stroke.append(tip)
    return connector


def link(slide, source, target, label, *, down=False, color=SLATE):
    connector = arrow(slide, label, source.left.inches, source.top.inches,
                      target.left.inches, target.top.inches, color)
    connector.begin_connect(source, 2 if down else 3)
    connector.end_connect(target, 0 if down else 1)


def centered(slide, label, x, y, width, color=MUTED, bold=False, size=12):
    text(slide, label, label, x, y, width, 0.33, size, color, bold, PP_ALIGN.CENTER)


def architecture(deck):
    slide = page(deck, 1, "시스템 구성", "외부 모델에는 질문과 열람이 허용된 문단만 보낸다",
                 "“반품 기한은 며칠인가요?”라는 질문을 예로, 검색부터 답변에 출처를 붙이는 과정까지 살펴봅니다.",
                 "문서 질의응답 설계 예시  /  실선은 요청과 조회, 점선은 응답")
    block(slide, "내부 검색 경계", 3.08, 2.01, 6.98, 4.15, "F5F7F9")
    for x, width, heading in (
        (LEFT, 2.24, "사용자 기기"), (3.08, 6.98, "사내 검색 영역"), (10.28, 2.43, "외부 모델 제공사")
    ):
        centered(slide, heading, x, 2.12, width, NAVY, True, 16)
        line(slide, x, 2.56, width, STRONG_RULE)
    ui = component(slide, "질문 화면", 0.64, 3.43, 2.02, "질문과 로그인 정보")
    api = component(slide, "질의 API", 3.34, 3.43, 2.38, "사용자·조직 확인")
    component(slide, "검색 서비스", 6.93, 3.43, 2.84, "허용 문서에서 문단 선택", primary=True)
    component(slide, "생성 모델", 10.52, 3.43, 2.17, "답변 초안 생성")
    link(slide, ui, api, "질문 전달")
    arrow(slide, "검색 요청", 5.72, 3.70, 6.93, 3.70)
    centered(slide, "검색 요청", 5.72, 3.36, 1.21, SLATE, size=12)
    arrow(slide, "발췌문 반환", 6.93, 4.11, 5.72, 4.11, dashed=True)
    centered(slide, "발췌문", 5.72, 4.15, 1.21, SLATE, size=12)
    arrow(slide, "생성 요청", 4.53, 3.43, 4.53, 3.10, TEAL, end=False)
    arrow(slide, "질문과 발췌문", 4.53, 3.10, 11.60, 3.10, TEAL, end=False)
    arrow(slide, "외부 모델 호출", 11.60, 3.10, 11.60, 3.43, TEAL)
    centered(slide, "질문 + 허용된 발췌문", 6.42, 2.68, 3.16, TEAL, True, TYPE["body"])
    component(slide, "권한 목록", 3.47, 5.36, 2.12, store=True)
    component(slide, "문서 색인", 7.23, 5.36, 2.24, store=True)
    for x, label in ((4.53, "권한 조회"), (8.35, "문단 검색")):
        arrow(slide, label, x, 4.30, x, 5.36)
        centered(slide, label, x + 0.05, 4.98, 1.35, SLATE, size=12)
    arrow(slide, "답변 초안 반환", 11.60, 4.30, 11.60, 4.79, dashed=True, end=False)
    arrow(slide, "질의 API로 반환", 11.60, 4.79, 5.35, 4.79, dashed=True, end=False)
    arrow(slide, "출처 결합", 5.35, 4.79, 5.35, 4.30, dashed=True)
    centered(slide, "답변 초안", 9.55, 4.39, 1.96)
    arrow(slide, "최종 답변 반환", 3.65, 4.30, 3.65, 4.79, dashed=True, end=False)
    arrow(slide, "답변과 출처", 3.65, 4.79, 1.65, 4.79, dashed=True, end=False)
    arrow(slide, "화면에 표시", 1.65, 4.79, 1.65, 4.30, dashed=True)
    centered(slide, "답변 + 출처", 1.79, 4.39, 1.72)
    text(slide, "데이터 범위", "전송 범위", LEFT, 6.46, 1.32, 0.35, 12, TEAL, True)
    text(slide, "외부 제공 데이터", "문서 원문과 권한 목록은 사내에 남습니다. 답변에 붙일 출처는 질의 API가 관리합니다.",
         2.04, 6.43, 10.68, 0.36, 14)


def lifelines(slide, actors, bottom=6.78):
    centers = (3.05, 5.86, 8.67, 11.48)
    for label, x in zip(actors, centers):
        centered(slide, label, x - 1.23, 1.97, 2.46, NAVY, True, 16)
        line(slide, x - 1.23, 2.39, 2.46, STRONG_RULE)
        block(slide, label + " 시간축", x, 2.39, 0.009, bottom - 2.39, RULE)

    def message(start, end, y, label, *, reply=False, focus=False):
        color = TEAL if focus else SLATE
        arrow(slide, label, centers[start], y, centers[end], y, color, dashed=reply)
        # Place the label between neighbouring lifelines, even on long calls.
        left = centers[max(start, end) - 1]
        centered(slide, label, left, y - 0.31, 2.81, color, focus, 12)
    return message


def phase(slide, y, heading, detail, *, highlight=False):
    line(slide, LEFT, y, 2.01, TEAL if highlight else STRONG_RULE)
    text(slide, heading, heading, LEFT, y + 0.13, 2.22, 0.33, 16, TEAL if highlight else NAVY, True)
    text(slide, detail, detail, LEFT, y + 0.53, 2.23, 0.66, 12, MUTED)


def sequence(deck):
    slide = page(deck, 2, "요청 시퀀스", "열람 가능한 근거가 없으면 모델 호출을 건너뛴다",
                 "“반품 기한은 며칠인가요?”라는 질문에 반품 규정 §4.2의 내용과 출처를 함께 돌려줍니다.",
                 "문서 질의응답 설계 예시  /  시간은 위에서 아래로 흐릅니다. 실선은 요청, 점선은 응답입니다.")
    message = lifelines(slide, ("질문 화면", "질의 API", "검색 서비스", "생성 모델"))
    phase(slide, 2.39, "공통 처리", "로그인 정보로\n열람 범위 결정")
    message(0, 1, 2.88, "반품 기한 질문")
    message(1, 2, 3.30, "질문과 열람 범위")
    message(2, 1, 3.72, "§4.2 발췌 또는 빈 결과", reply=True)
    phase(slide, 3.92, "근거가 있을 때", "문단 ID로\n원문 링크 연결", highlight=True)
    message(1, 3, 4.42, "질문과 §4.2 발췌", focus=True)
    message(3, 1, 4.93, "수령 후 14일", reply=True)
    message(1, 0, 5.41, "수령 후 14일 · §4.2", reply=True, focus=True)
    phase(slide, 5.62, "근거가 없을 때", "모델 호출 생략")
    message(1, 0, 6.33, "‘근거 없음’ 반환", reply=True)
    text(slide, "빈 결과 안내", "검색 범위에 맞는 문단이 없습니다.", 6.00, 5.99, 2.56, 0.66, 12, MUTED)


def offline_sync(deck):
    slide = page(deck, 3, "조건부 동기화", "기기 저장과 서버 반영은 서로 다른 시점에 끝난다",
                 "현장에서 A 품목 20개를 주문 초안으로 저장합니다. 연결이 끊겨도 다음 주문을 입력할 수 있습니다.",
                 "주문 초안 동기화 예시  /  실선은 요청, 점선은 응답입니다. 완료 여부는 서버의 처리 기록으로 확인합니다.")
    message = lifelines(slide, ("입력 화면", "로컬 저장소", "동기화 API", "서버 원장"), bottom=6.38)
    phase(slide, 2.39, "기기 저장", "연결 없이도\n다음 입력 가능")
    message(0, 1, 2.97, "주문 초안 · JOB-204")
    message(1, 0, 3.46, "기기 저장 확인", reply=True)
    phase(slide, 3.69, "서버 동기화", "연결 및 로그인\n확인 후 전송", highlight=True)
    message(1, 2, 4.18, "JOB-204 전송", focus=True)
    message(2, 3, 4.65, "작업 ID로 중복 확인")
    message(3, 2, 5.12, "신규 또는 기존 영수증", reply=True)
    message(2, 1, 5.58, "영수증과 반영 버전", reply=True, focus=True)
    message(1, 0, 6.03, "동기화 완료", reply=True)
    line(slide, LEFT, 6.38, WIDTH)
    text(slide, "재시도", "응답이 끊기면", LEFT, 6.52, 2.1, 0.32, 12, TEAL, True)
    text(slide, "재처리 규칙", "같은 작업 ID로 재전송합니다. 이미 반영한 작업이면 서버가 기존 영수증을 돌려줍니다.",
         2.81, 6.52, 9.90, 0.32, 14)


def role_map(deck):
    slide = page(deck, 4, "에이전트와 연동 시스템", "주문 에이전트는 재고를 조회하고 주문만 등록한다",
                 "“A 품목 20개를 주문해 줘”라는 요청은 주문 에이전트가 맡습니다. 재고 시스템에서는 가용 수량만 읽습니다.",
                 "주문 처리 설계 예시  /  실선은 담당 업무, 점선은 읽기 전용 조회입니다.")
    text(slide, "역할", "업무 역할", LEFT, 2.32, 1.54, 0.33, 12, MUTED, True)
    text(slide, "시스템", "연동 시스템", LEFT, 4.21, 1.54, 0.33, 12, MUTED, True)
    for x, role, action, system, state in (
        (2.26, "재고", "입출고와 실사", "재고 시스템", "수량 조정"),
        (5.97, "주문", "주문안 작성과 등록", "주문 시스템", "승인 후 등록"),
        (9.68, "배송", "출고 요청과 추적", "배송 시스템", "배송 지시"),
    ):
        active = role == "주문"
        agent = component(slide, role + " 에이전트", x, 2.05, 2.88, action, primary=active)
        destination = component(slide, system, x, 4.07, 2.88, primary=active)
        link(slide, agent, destination, state, down=True, color=TEAL if active else SLATE)
        text(slide, state, state, x + 1.59, 3.32, 1.67, 0.32, 12, TEAL if active else MUTED, active)
    arrow(slide, "가용 수량 요청", 6.15, 2.92, 4.97, 4.07, TEAL, dashed=True)
    text(slide, "참조 업무", "가용 수량 조회", 5.60, 3.62, 1.72, 0.30, 12, TEAL, True)
    line(slide, LEFT, 5.02, WIDTH, STRONG_RULE)
    for x, heading, detail in (
        (LEFT, "모델의 판단", "품목과 수량을 해석하고\n재고 조회와 주문안을 제안합니다."),
        (4.77, "코드의 집행", "권한과 승인된 수량을 대조한 뒤\n주문 시스템에 등록합니다."),
        (8.90, "공통 기능", "역할을 전환해도 요청 ID와\n승인 내역, 처리 이력을 보존합니다."),
    ):
        text(slide, heading, heading, x, 5.31, 3.76, 0.35, 16, NAVY, True)
        text(slide, detail, detail, x, 5.80, 3.96, 0.75, 14)


def approval_flow(deck):
    slide = page(deck, 5, "변경 요청과 승인", "주문을 확정하기 전에 승인한 버전과 권한을 다시 확인한다",
                 "주문 수량을 15개에서 20개로 수정합니다. 승인 후 수량이 다시 바뀌면 새 버전에 대한 승인이 필요합니다.",
                 "처리 영수증 예시  /  REQ-218 · v2    주문 수량 15개 → 20개    반영 완료")
    start = component(slide, "요청 분류", LEFT, 2.30, 1.94, "조회 또는 변경")
    read = component(slide, "주문 조회", 3.50, 2.30, 2.27, "현재 상태 확인")
    result = component(slide, "결과 반환", 6.72, 2.30, 2.38, "주문 번호와 수량")
    draft = component(slide, "변경안 저장", LEFT, 4.22, 1.94, "REQ-218 · v2")
    wait = component(slide, "승인 대기", 3.50, 4.22, 2.27, "작업 상태 보관", primary=True)
    check = component(slide, "재개 시 검증", 6.72, 4.22, 2.38, "버전과 실행 권한", primary=True)
    write = component(slide, "주문 변경", 10.19, 4.22, 2.49, "승인한 수량 반영")
    receipt = component(slide, "처리 결과 기록", 10.19, 6.01, 2.49)
    component(slide, "실행 없이 종료", 3.50, 6.01, 5.60)
    link(slide, start, read, "조회")
    link(slide, read, result, "조회 완료")
    link(slide, start, draft, "변경", down=True)
    link(slide, draft, wait, "저장 완료")
    link(slide, wait, check, "승인", color=TEAL)
    link(slide, check, write, "일치", color=TEAL)
    link(slide, write, receipt, "처리 결과", down=True)
    arrow(slide, "거절", 4.63, 5.09, 4.63, 6.01)
    arrow(slide, "검증 실패", 7.91, 5.09, 7.91, 6.01)
    for label, x, y in (("조회", 2.79, 2.32), ("변경", 1.76, 3.51), ("승인", 6.00, 4.25),
                        ("통과", 9.39, 4.25), ("거절", 4.80, 5.37), ("불일치", 8.10, 5.37)):
        text(slide, label + " 조건", label, x, y, 1.45, 0.32, 12, TEAL, True)
    text(slide, "읽기 전용", "조회만 하면 승인 절차 없이\n현재 값을 돌려줍니다.", 9.64, 2.41, 3.04, 0.70, 12, MUTED)


def runtime(deck):
    slide = page(deck, 6, "요청 한 건의 실행 경로", "승인 응답이 오면 저장한 요청을 이어서 처리한다",
                 "REQ-218의 실행 상태를 저장합니다. 승인 응답이 도착하면 같은 요청 ID로 변경안과 사용자 권한을 확인합니다.",
                 "요청 처리 설계 예시  /  실선은 진행 방향, 점선은 이전 단계로 돌아오는 경로입니다.")
    x = [LEFT, 3.86, 7.10, 10.34]
    width = 2.36
    top = [
        ("요청 접수", "POST /requests"),
        ("입력 해석", "선택값 · 자연어"),
        ("역할 결정", "문맥 복원 · 전환"),
        ("모델 실행", "다음 도구 선택"),
    ]
    bottom = [
        ("응답 전송", "상태 저장 · SSE"),
        ("실행 및 기록", "주문 번호 · 버전"),
        ("실행 조건 확인", "승인·권한 검증"),
        ("도구 검사", "역할 · 허용 범위"),
    ]
    for i, (heading, detail) in enumerate(top):
        component(slide, heading, x[i], 2.12, width, detail)
    for i, (heading, detail) in enumerate(bottom):
        component(slide, heading, x[i], 4.36, width, detail, primary=i == 2)
    for i in range(3):
        arrow(slide, "요청 처리", x[i] + width, 2.55, x[i+1], 2.55)
        arrow(slide, "실행 결과 전달", x[i+1], 4.79, x[i] + width, 4.79)
    arrow(slide, "도구 요청", 11.08, 2.99, 11.08, 4.36)
    arrow(slide, "조회 결과", 11.96, 4.36, 11.96, 2.99, TEAL, dashed=True)
    centered(slide, "도구 요청", 9.22, 3.46, 1.36, SLATE, size=12)
    centered(slide, "조회 결과", 12.02, 3.46, 1.04, TEAL, size=12)
    arrow(slide, "선택값 처리", 5.04, 2.99, 5.04, 3.62, SLATE, end=False)
    arrow(slide, "즉시 반환", 5.04, 3.62, 1.80, 3.62, SLATE, end=False)
    arrow(slide, "안내 종료", 1.80, 3.62, 1.80, 4.36)
    centered(slide, "안내만 필요한 선택값", 1.86, 3.24, 3.11, SLATE, size=12)
    arrow(slide, "모델의 최종 답변", 10.62, 2.99, 10.62, 4.00, SLATE, end=False)
    arrow(slide, "조회 응답 전달", 10.62, 4.00, 2.47, 4.00, SLATE, end=False)
    arrow(slide, "응답 전송", 2.47, 4.00, 2.47, 4.36)
    centered(slide, "조회만으로 답변할 수 있을 때", 5.29, 3.59, 3.95, SLATE, size=12)
    component(slide, "승인 대기", 7.10, 6.06, width, primary=True)
    arrow(slide, "실행 보류", 8.80, 5.23, 8.80, 6.06, TEAL)
    arrow(slide, "동일한 요청 재개", 7.76, 6.06, 7.76, 5.23, TEAL, dashed=True)
    text(slide, "재개", "승인 응답으로 재개", 5.63, 5.49, 2.10, 0.33, 12, TEAL, True)
    text(slide, "대기", "변경안과 상태 저장", 8.96, 5.49, 2.70, 0.33, 12, TEAL, True)
    centered(slide, "통과", 6.24, 4.41, 0.85, TEAL, True, 12)
    text(slide, "재개 경로", "POST /approvals", 9.75, 6.17, 2.94, 0.35, 12, MUTED)


def gallery(deck, directory):
    palettes = json.loads((Path(__file__).parent.parent / "palettes.json").read_text(encoding="utf-8"))
    names = ("시스템 구성", "요청 시퀀스", "조건부 동기화", "업무 역할과 시스템", "변경 승인", "실행 경로")
    gap = 0.18
    width = (WIDTH - gap * 2) / 3
    height = width * 9 / 16
    for mode in ("light", "dark", "warm"):
        palette = palettes[mode]
        slide = deck.slides.add_slide(deck.slide_layouts[6])
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = RGBColor.from_string(palette["surface"][1:])
        title_color = palette["heading"][1:]
        block(slide, "상단 색상선", 0, 0, SLIDE_WIDTH, 0.065, title_color)
        text(slide, "팔레트", palette["label"], LEFT, 0.34, 6, 0.56, TYPE["title"], title_color, True)
        text(slide, "예시 안내", "Slidev 아키텍처 시안", LEFT + 6, 0.56, WIDTH - 6, 0.35,
             TYPE["detail"], palette["muted"][1:], align=PP_ALIGN.RIGHT)
        for index, name in enumerate(names):
            row, column = divmod(index, 3)
            x = LEFT + column * (width + gap)
            y = 1.22 + row * 2.85
            image = directory / f"{mode}-{index + 1}.png"
            preview = slide.shapes.add_picture(str(image), Inches(x), Inches(y), Inches(width), Inches(height))
            preview.name = f"{palette['label']} · {name}"
            preview.click_action.target_slide = deck.slides[index]
            text(slide, name, name, x, y + height + 0.10, width, 0.32, TYPE["body"], title_color, True)
        line(slide, LEFT, 6.87, WIDTH, palette["border"][1:])
        text(slide, "이동 안내", "슬라이드 쇼에서 그림을 선택하면 해당 주제의 편집용 슬라이드로 이동합니다.",
             LEFT, 7.04, WIDTH - 0.65, 0.26, TYPE["source"], palette["muted"][1:])
        text(slide, "페이지", str(len(deck.slides)), LEFT + WIDTH - 0.53, 7.04, 0.53, 0.26,
             TYPE["source"], palette["muted"][1:], align=PP_ALIGN.RIGHT)


def build(destination, diagrams=False, previews=None):
    deck = Presentation()
    deck.slide_width = Inches(SLIDE_WIDTH)
    deck.slide_height = Inches(7.5)
    deck.core_properties.title = "시스템 구성과 요청 처리 흐름" if diagrams else "기술 검토와 일정 비교"
    deck.core_properties.subject = "편집 가능한 발표자료 비교 예시"
    deck.core_properties.author = "Presentation Templates"
    pages = (architecture, sequence, offline_sync, role_map, approval_flow, runtime) if diagrams else (
        status, diagnosis, example, timeline
    )
    for draw_page in pages:
        draw_page(deck)
    if previews:
        gallery(deck, previews)
    deck.save(destination)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--architecture", action="store_true", help="Build the system and sequence diagrams")
    parser.add_argument("--previews", type=Path, help="Directory of Slidev PNGs for the architecture gallery")
    parser.add_argument("output", nargs="?", type=Path)
    args = parser.parse_args()
    if args.previews and not args.architecture:
        parser.error("--previews requires --architecture")
    filename = "architecture.pptx" if args.architecture else "comparison-brief.pptx"
    build(args.output or Path(__file__).with_name(filename), args.architecture, args.previews)
