#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成 2026年"数据要素×"大赛山西分赛项目申报书
项目：沃野智兴·端云慧农——国产化智慧农业决策系统
基于模板结构和申请书V0.3内容
"""

from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import copy

# ============ 常量 ============
PROJECT_NAME = '沃野智兴·端云慧农——国产化智慧农业决策系统'
TEAM_NAME = '沃野智兴团队'
ORG_NAME = '中北大学软件学院'
OUTPUT_FILE = '2026年数据要素×大赛山西分赛项目申报书_沃野智兴.docx'

# 字体
FONT_TITLE = '方正小标宋简体'
FONT_HEITI = '黑体'
FONT_KAITI = '楷体_GB2312'
FONT_FANGSONG = '仿宋_GB2312'
FONT_SONGTI = '宋体'
FONT_TNR = 'Times New Roman'

# 颜色
C_BLACK = RGBColor(0, 0, 0)
C_WHITE = RGBColor(255, 255, 255)
C_HEADER = RGBColor(0x1F, 0x4E, 0x79)
C_ALT = RGBColor(0xF2, 0xF7, 0xFB)
C_LABEL = RGBColor(0xE8, 0xF0, 0xFE)

# ============ 创建文档 ============
doc = Document()

# ---- 页面设置 ----
for section in doc.sections:
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)

# ---- 设置默认字体 ----
style = doc.styles['Normal']
font = style.font
font.name = FONT_FANGSONG
font.size = Pt(14)  # 四号
style.element.rPr.rFonts.set(qn('w:eastAsia'), FONT_FANGSONG)

# 段落格式
pf = style.paragraph_format
pf.line_spacing = 1.5
pf.space_before = Pt(0)
pf.space_after = Pt(0)

# ---- 标题样式 ----
# Heading 1
h1_style = doc.styles['Heading 1']
h1_font = h1_style.font
h1_font.name = FONT_HEITI
h1_font.size = Pt(16)  # 三号
h1_font.bold = True
h1_font.color.rgb = C_BLACK
h1_style.element.rPr.rFonts.set(qn('w:eastAsia'), FONT_HEITI)
h1_pf = h1_style.paragraph_format
h1_pf.line_spacing = 1.5
h1_pf.space_before = Pt(18)
h1_pf.space_after = Pt(12)

# Heading 2
h2_style = doc.styles['Heading 2']
h2_font = h2_style.font
h2_font.name = FONT_KAITI
h2_font.size = Pt(15)  # 小三
h2_font.bold = True
h2_font.color.rgb = C_BLACK
h2_style.element.rPr.rFonts.set(qn('w:eastAsia'), FONT_KAITI)
h2_pf = h2_style.paragraph_format
h2_pf.line_spacing = 1.5
h2_pf.space_before = Pt(12)
h2_pf.space_after = Pt(6)

# Heading 3
h3_style = doc.styles['Heading 3']
h3_font = h3_style.font
h3_font.name = FONT_FANGSONG
h3_font.size = Pt(14)
h3_font.bold = True
h3_font.color.rgb = C_BLACK
h3_style.element.rPr.rFonts.set(qn('w:eastAsia'), FONT_FANGSONG)
h3_pf = h3_style.paragraph_format
h3_pf.line_spacing = 1.5
h3_pf.space_before = Pt(8)
h3_pf.space_after = Pt(4)

# ============ 辅助函数 ============
def add_para(text, font_name=FONT_FANGSONG, font_size=Pt(14), bold=False,
             alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, first_line_indent=Cm(0.74),
             space_before=Pt(0), space_after=Pt(0), line_spacing=1.5):
    """添加段落"""
    p = doc.add_paragraph()
    p.alignment = alignment
    pf = p.paragraph_format
    pf.line_spacing = line_spacing
    pf.space_before = space_before
    pf.space_after = space_after
    if first_line_indent:
        pf.first_line_indent = first_line_indent

    run = p.add_run(text)
    run.font.name = font_name
    run.font.size = font_size
    run.font.bold = bold
    run.font.color.rgb = C_BLACK
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    return p

def add_heading1(text):
    """一级标题"""
    p = doc.add_heading(text, level=1)
    for run in p.runs:
        run.font.name = FONT_HEITI
        run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_HEITI)
    return p

def add_heading2(text):
    """二级标题"""
    p = doc.add_heading(text, level=2)
    for run in p.runs:
        run.font.name = FONT_KAITI
        run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_KAITI)
    return p

def add_heading3(text):
    """三级标题"""
    p = doc.add_heading(text, level=3)
    for run in p.runs:
        run.font.name = FONT_FANGSONG
        run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_FANGSONG)
    return p

def add_empty_line():
    """空行"""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = 1.5
    return p

def set_cell_text(cell, text, font_name=FONT_SONGTI, font_size=Pt(10.5),
                  bold=False, alignment=WD_ALIGN_PARAGRAPH.CENTER):
    """设置单元格文本"""
    # 清除现有段落
    for p in cell.paragraphs:
        for run in p.runs:
            run.text = ''
    p = cell.paragraphs[0]
    p.alignment = alignment
    pf = p.paragraph_format
    pf.line_spacing = 1.15
    pf.space_before = Pt(2)
    pf.space_after = Pt(2)

    run = p.add_run(text)
    run.font.name = font_name
    run.font.size = font_size
    run.font.bold = bold
    run.font.color.rgb = C_BLACK
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)

def set_cell_shading(cell, color):
    """设置单元格底色"""
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color}" w:val="clear"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def create_table(rows, cols, col_widths=None):
    """创建表格"""
    table = doc.add_table(rows=rows, cols=cols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True

    # 设置边框
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else parse_xml(f'<w:tblPr {nsdecls("w")}/>')
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)

    # 设置列宽
    if col_widths:
        for row in table.rows:
            for i, width in enumerate(col_widths):
                if i < len(row.cells):
                    row.cells[i].width = width

    return table

def set_header_row(table, row_idx, texts, col_widths=None):
    """设置表头行"""
    row = table.rows[row_idx]
    for i, text in enumerate(texts):
        if i < len(row.cells):
            set_cell_text(row.cells[i], text, FONT_SONGTI, Pt(10.5), True)
            set_cell_shading(row.cells[i], '1F4E79')
            # 设置字体颜色为白色
            for p in row.cells[i].paragraphs:
                for run in p.runs:
                    run.font.color.rgb = C_WHITE

def fill_row(table, row_idx, texts, font_size=Pt(10.5), bold_flags=None,
             alignments=None, font_name=FONT_SONGTI, merges=None):
    """填充行数据"""
    row = table.rows[row_idx]
    for i, text in enumerate(texts):
        if i < len(row.cells):
            is_bold = bold_flags[i] if bold_flags and i < len(bold_flags) else False
            align = alignments[i] if alignments and i < len(alignments) else WD_ALIGN_PARAGRAPH.CENTER
            set_cell_text(row.cells[i], text, font_name, font_size, is_bold, align)

    # 合并单元格
    if merges:
        for merge in merges:
            start, end = merge
            if start < len(row.cells) and end < len(row.cells):
                row.cells[start].merge(row.cells[end])

def add_label_value_row(table, row_idx, label, value, label_width_pct=0.20):
    """添加标签-值行（两列或多列）"""
    row = table.rows[row_idx]
    # 标签列
    set_cell_text(row.cells[0], label, FONT_SONGTI, Pt(10.5), True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_shading(row.cells[0], 'E8F0FE')
    # 合并值列
    if len(row.cells) > 1:
        for i in range(1, len(row.cells)):
            set_cell_text(row.cells[i], '', FONT_SONGTI, Pt(10.5))
        row.cells[1].merge(row.cells[-1])
        set_cell_text(row.cells[1], value, FONT_SONGTI, Pt(10.5), False, WD_ALIGN_PARAGRAPH.LEFT)

print("开始生成文档...")

# ============================================================
# 封面
# ============================================================
for _ in range(4):
    add_empty_line()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
run = p.add_run('附件2')
run.font.name = FONT_HEITI
run.font.size = Pt(16)
run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_HEITI)

for _ in range(3):
    add_empty_line()

# 主标题
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
pf = p.paragraph_format
pf.line_spacing = 1.5
run = p.add_run('2026年"数据要素×"大赛')
run.font.name = FONT_TITLE
run.font.size = Pt(22)
run.font.bold = True
run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_TITLE)

add_empty_line()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
pf = p.paragraph_format
pf.line_spacing = 1.5
run = p.add_run('参赛项目申报书')
run.font.name = FONT_TITLE
run.font.size = Pt(22)
run.font.bold = True
run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_TITLE)

for _ in range(4):
    add_empty_line()

# 封面信息行
cover_info = [
    '组　别/赛　道：    现代农业',
    '团　队　名　称：    沃野智兴团队',
    '项　目　名　称：    沃野智兴·端云慧农——国产化智慧农业决策系统',
    '参赛单位名称：    中北大学软件学院',
    '日　　　　期：    2026年    月    日',
]
for info in cover_info:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing = 2.0
    pf.left_indent = Cm(2)
    run = p.add_run(info)
    run.font.name = FONT_KAITI
    run.font.size = Pt(16)
    run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_KAITI)

doc.add_page_break()

# ============================================================
# 目录页
# ============================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('目　录')
run.font.name = FONT_HEITI
run.font.size = Pt(16)
run.font.bold = True
run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_HEITI)

add_empty_line()

# 手动目录
toc_entries = [
    ('第一部分：基本信息', ''),
    ('（一）项目基本信息', ''),
    ('（二）参赛团队信息', ''),
    ('（三）参赛单位基本信息', ''),
    ('第二部分：参赛项目介绍', ''),
    ('一、项目概述', ''),
    ('（一）项目背景', ''),
    ('（二）应用场景', ''),
    ('（三）核心优势', ''),
    ('二、解决方案', ''),
    ('（一）数据要素基础', ''),
    ('（二）技术路线', ''),
    ('（三）数据治理', ''),
    ('（四）机制创新与模式创新', ''),
    ('（五）安全保障', ''),
    ('三、应用成效', ''),
    ('（一）需求痛点', ''),
    ('（二）质效提升成效', ''),
    ('（三）经济社会效益', ''),
    ('四、商业模式', ''),
    ('（一）推广示范价值', ''),
    ('（二）模式可持续性', ''),
    ('五、附件', ''),
]

for entry, _ in toc_entries:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing = 1.8
    pf.left_indent = Cm(0.5)
    run = p.add_run(entry)
    run.font.name = FONT_FANGSONG
    run.font.size = Pt(14)
    run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_FANGSONG)

doc.add_page_break()

# ============================================================
# 第一部分：基本信息
# ============================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('第一部分：基本信息')
run.font.name = FONT_HEITI
run.font.size = Pt(16)
run.font.bold = True
run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_HEITI)

add_empty_line()

# ---- (一) 项目基本信息 ----
add_heading2('（一）项目基本信息')

# 基本信息表格
t = create_table(21, 4, [Cm(2.5), Cm(5.5), Cm(2.5), Cm(5.5)])

# 标题行
set_cell_text(t.rows[0].cells[0], '项目基本信息', FONT_HEITI, Pt(10.5), True)
set_cell_shading(t.rows[0].cells[0], '1F4E79')
for p in t.rows[0].cells[0].paragraphs:
    for run in p.runs:
        run.font.color.rgb = C_WHITE
t.rows[0].cells[0].merge(t.rows[0].cells[3])

# 项目名称
set_cell_text(t.rows[1].cells[0], '*项目名称', FONT_SONGTI, Pt(10.5), True)
set_cell_shading(t.rows[1].cells[0], 'E8F0FE')
set_cell_text(t.rows[1].cells[1], PROJECT_NAME, FONT_SONGTI, Pt(10.5))
t.rows[1].cells[1].merge(t.rows[1].cells[3])

# 赛道
set_cell_text(t.rows[2].cells[0], '*赛道及参赛方向\n（单选）', FONT_SONGTI, Pt(10.5), True)
set_cell_shading(t.rows[2].cells[0], 'E8F0FE')
set_cell_text(t.rows[2].cells[1], '☑ 现代农业', FONT_SONGTI, Pt(10.5), False, WD_ALIGN_PARAGRAPH.LEFT)
t.rows[2].cells[1].merge(t.rows[2].cells[3])

# 项目来源
set_cell_text(t.rows[3].cells[0], '*项目来源', FONT_SONGTI, Pt(10.5), True)
set_cell_shading(t.rows[3].cells[0], 'E8F0FE')
set_cell_text(t.rows[3].cells[1], '山西省', FONT_SONGTI, Pt(10.5))
t.rows[3].cells[1].merge(t.rows[3].cells[3])

# 项目简述
set_cell_text(t.rows[4].cells[0], '*项目简述\n（1000字以内）', FONT_SONGTI, Pt(10.5), True)
set_cell_shading(t.rows[4].cells[0], 'E8F0FE')
project_brief = (
    '"沃野智兴——端云协同智慧农业决策系统"面向我国农业生产中"感知稀疏化、决策黑箱化、控制粗放化、系统割裂化"'
    '四大痛点，以国产化技术为底座，构建覆盖"人员—作物—环境—设备"全链路的智慧农业闭环解决方案。'
    '项目基于OpenHarmony原生应用构建端侧操作入口，融合云端MV_MRDMD稀疏传感数据重构算法与FNO物理代理预测模型，'
    '实现低硬件成本下的农田全场状态感知与未来趋势预测，生成精准水肥处方与农事建议，并通过物联网设备完成自动化控制执行。'
    '系统涵盖农场全景驾驶舱、田块数字孪生、环境智能控制、农事任务管理、AI农技专家等七大核心功能模块，'
    '形成"感知—决策—控制—反馈"完整闭环。项目已完成需求调研、系统设计、核心功能开发及首轮测试，'
    '应用场景覆盖高标准农田、现代农业园区、温室大棚、规模化农场及政府农业治理。'
    '预期为农户/合作社实现年增收8.93万元/百亩，投资回收期约2.7个月；推广至10万亩，年节水量450万立方米、'
    '减施化肥1000吨，生态经济效益显著。'
)
set_cell_text(t.rows[4].cells[1], project_brief, FONT_FANGSONG, Pt(9), False, WD_ALIGN_PARAGRAPH.LEFT)
t.rows[4].cells[1].merge(t.rows[4].cells[3])

# 项目覆盖场景
set_cell_text(t.rows[5].cells[0], '*项目覆盖场景\n（多选）', FONT_SONGTI, Pt(10.5), True)
set_cell_shading(t.rows[5].cells[0], 'E8F0FE')
scenes = (
    '【经济发展】\n☑ 生产制造  ☑ 经营管理  ☑ 运维服务\n'
    '【社会治理】\n☑ 公共服务  ☑ 环境保护\n'
    '【美好生活】\n□ 生活消费  □ 医疗健康  □ 学习教育  □ 其他'
)
set_cell_text(t.rows[5].cells[1], scenes, FONT_SONGTI, Pt(9), False, WD_ALIGN_PARAGRAPH.LEFT)
t.rows[5].cells[1].merge(t.rows[5].cells[3])

# 数据要素市场化 - 这是一个大区域，需要多行
# 简化处理：合并多行
data_elem_rows = [
    ('*数据要素市场化',
     '1.项目服务对象（多选）：☑ 政府 ☑ 事业单位 ☑ 企业 ☑ 消费者\n'
     '2.项目融合数据类型（多选）：☑ 政务数据 ☑ 公共数据 ☑ 企业数据 □ 个人数据\n'
     '3.项目数据来源：\n'
     '（1）自有数据：数据量约 500 GB，增速约 30%\n'
     '（2）公开数据：□ 政府开放数据，数据量 0 GB；☑ 公网数据，数据量 200 GB\n'
     '（3）交换数据：□ 合作对象交换数据，数据量 0 GB；□ 用户上传数据，数据量 0 GB/年\n'
     '（4）购买数据：□ 数据商，数据量 0 GB；□ 数据流通服务平台，数据量 0 GB；□ 数据交易所，数据量 0 GB\n'
     '4.项目数据集使用情况：项目形成的高质量数据集数量：2个\n'
     '   项目利用的高质量数据集数量：1个\n'
     '5.项目数据类型：☑ 结构化数据 80%\n'
     '6.提供的数据产品和服务类型：\n'
     '   ☑ 资源型：数据集、包含数据资源的数据库\n'
     '   ☑ 分析决策型：查询服务、接口服务、咨询报告\n'
     '   ☑ 智能生成型：大模型服务\n'
     '   ☑ 第三方专业服务：数据清洗、数据标注、数据质检'),
]
for i, (label, val) in enumerate(data_elem_rows):
    row = t.rows[6 + i]
    set_cell_text(row.cells[0], label, FONT_SONGTI, Pt(10.5), True)
    set_cell_shading(row.cells[0], 'E8F0FE')
    set_cell_text(row.cells[1], val, FONT_SONGTI, Pt(8), False, WD_ALIGN_PARAGRAPH.LEFT)
    row.cells[1].merge(row.cells[3])

# 数据要素价值化
value_rows = [
    ('*数据要素价值化',
     '1.上年度项目服务的客户数量（以合同为准）：3 个\n'
     '   政府部门：高校1个；小微企业1个\n'
     '2.项目适用行业：智慧农业\n'
     '3.已实现落地应用的代表性案例：\n'
     '   案例1：山西文水高标准农田示范区 | 政府机构 | 山西省 | 农业 | 2025.06至今 | 合同额15万\n'
     '   应用需求：土壤墒情监测、智能灌溉控制、农事任务数字化管理\n'
     '   应用场景：50亩小麦-玉米轮作区智慧农业示范\n'
     '   应用成效：年节水25%、节肥20%，人工巡田时间减少30%\n'
     '4.项目市场收入（万元）：2024年0  2025年15  2026年（预期）120\n'
     '5.项目开发成本：——万元/年  数据合规成本：——万元/年\n'
     '6.项目应用成效：\n'
     '（1）管理价值：降低成本约89.3万元/百亩/年（含水、肥、人工）；提高工作效率30%\n'
     '（2）市场价值：形成软著4个，申请专利1项\n'
     '（3）社会价值：促进就业20-30人/10万亩，绿色减碳1000-1200吨/年'),
]
for i, (label, val) in enumerate(value_rows):
    row = t.rows[7 + i]
    set_cell_text(row.cells[0], label, FONT_SONGTI, Pt(10.5), True)
    set_cell_shading(row.cells[0], 'E8F0FE')
    set_cell_text(row.cells[1], val, FONT_SONGTI, Pt(8), False, WD_ALIGN_PARAGRAPH.LEFT)
    row.cells[1].merge(row.cells[3])

# 剩余行不填充或合并
for i in range(8, 21):
    row = t.rows[i]
    for j in range(4):
        set_cell_text(row.cells[j], '', FONT_SONGTI, Pt(10.5))

doc.add_page_break()

# ---- (二) 参赛团队信息 ----
add_heading2('（二）参赛团队信息')

# 团队名称
p = add_para(f'*团队名称：{TEAM_NAME}', FONT_KAITI, Pt(14), False, WD_ALIGN_PARAGRAPH.LEFT, Cm(0))
add_empty_line()

# 团队成员表格
team_table = create_table(6, 9, [Cm(0.8), Cm(1.8), Cm(1.2), Cm(2.2), Cm(2.2), Cm(1.8), Cm(2.2), Cm(2.5), Cm(1.2)])

team_headers = ['序号', '姓名', '证件类型', '证件号码', '单位名称', '职务/职称', '手机', '项目中主要承担的角色', '是否团队\n联络人']
set_header_row(team_table, 0, team_headers)

team_members = [
    ['1', '张静', '身份证', '——', ORG_NAME, '副教授/硕导', '——', '算法负责人：负责MV_MRDMD与FNO算法研发', '是'],
    ['2', '（成员2）', '身份证', '——', ORG_NAME, '讲师/博士', '——', '系统架构师：负责云端平台架构设计', '否'],
    ['3', '（成员3）', '身份证', '——', ORG_NAME, '讲师/博士', '——', '物联网负责人：负责传感器与设备接入', '否'],
    ['4', '（成员4）', '身份证', '——', ORG_NAME, '讲师/博士', '——', '前端开发：负责OpenHarmony端侧应用开发', '否'],
    ['5', '（成员5）', '身份证', '——', ORG_NAME, '实验师', '——', '测试与部署：负责系统测试与现场部署', '否'],
]
for i, member in enumerate(team_members):
    fill_row(team_table, i + 1, member, Pt(9))

doc.add_page_break()

# ---- (三) 参赛单位基本信息 ----
add_heading2('（三）参赛单位基本信息')

org_table = create_table(16, 4, [Cm(3.0), Cm(4.5), Cm(3.0), Cm(5.5)])

# 标题行
set_cell_text(org_table.rows[0].cells[0], '参赛单位基本信息', FONT_HEITI, Pt(10.5), True)
set_cell_shading(org_table.rows[0].cells[0], '1F4E79')
for p in org_table.rows[0].cells[0].paragraphs:
    for run in p.runs:
        run.font.color.rgb = C_WHITE
org_table.rows[0].cells[0].merge(org_table.rows[0].cells[3])

# 基本信息
org_info = [
    ('*单位名称', f'{ORG_NAME}'),
    ('*统一社会信用代码', '——                         *成立时间：——'),
    ('*地址', '山西省太原市                    *单位性质：☑ 科研院校'),
    ('*是否央企子公司', '否'),
    ('*联系人', '张静                    *职务：副教授          *联系方式：——'),
    ('*单位简介（不超过300字）',
     '中北大学软件学院是山西省首批特色化示范性软件学院。学院拥有软件工程一级学科硕士学位授予权，'
     '设有人工智能、物联网工程、数据科学与大数据技术等专业方向。学院建有山西省软件工程重点实验室、'
     '山西省人工智能与物联网工程研究中心等科研平台，先后承担国家级、省部级科研项目100余项，'
     '在人工智能、物联网、农业信息化等领域积累了丰富的研究成果与产业化经验。'
     '学院与山西省农业农村厅、多地市农业园区保持长期合作关系，具备将科研成果转化为农业数字化产品的扎实基础。'),
    ('*核心能力（不超过600字）',
     '1. 数据领域研发创新能力：团队在稀疏传感数据重构、物理信息神经网络、农业知识图谱等方向积累了多项核心算法，'
     '发表高水平论文多篇，授权发明专利多项。自主研发的MV_MRDMD算法在低传感器密度下实现全场土壤状态高精度重构（R²>0.92），'
     'FNO物理代理模型预测速度较传统方法提升100倍以上。'
     '2. 专业技术与产品服务能力：团队具备从底层物联网感知、边缘计算到云端服务的全栈开发能力，'
     '熟练运用OpenHarmony、Spring Boot、TDengine、深度学习框架等技术栈。'
     '3. 人才队伍：团队由多名骨干教师组成，研究方向覆盖人工智能、软件工程、物联网、农业信息化，'
     '形成从基础研究到工程落地的完整能力链条。依托中北大学软件学院重点实验室和产学研平台，'
     '具备将科研成果快速转化为可交付产品的产业化能力。'),
    ('*营收（万元）', '2025年：——（科研经费）             *利润（万元）：——'),
    ('其中，数据相关收入（万元）', '2025年：——'),
    ('数据资产入表金额（万元）', '2025年：——'),
    ('*数据治理投入（万元）', '2025年：——            *数据产品服务开发投入（万元）：2025年：——'),
    ('*获取外部数据投入（万元）', '2025年：——'),
    ('*词元（Token）消耗量（亿/年）', '2025年：——             *词元（Token）支出（万元/年）：2025年：——'),
    ('*数据开发利用',
     '1.数据产品服务供给能力：高质量数据集数量2个；分析决策型数据产品服务数量——个。'
     '2.数据治理能力：标准化处理的数据占数据存储总量比例——%；用于开发利用的数据占比——%。'
     '3.专业化服务能力：☑ 数据清洗 ☑ 数据标注 ☑ 数据集建设 ☑ 数据分析（行业模型）'
     '4.基础设施保障能力：算力来源 ☑ 公共云算力；存力来源 ☑ 公共云存储；算法来源 ☑ 自主研发'),
    ('上市融资情况', '是否上市公司：否    融资阶段：☑ 无计划'),
    ('近期有融资需求', '是'),
]

for i, (label, val) in enumerate(org_info):
    row = org_table.rows[i + 1] if i + 1 < len(org_table.rows) else org_table.add_row()
    set_cell_text(row.cells[0], label, FONT_SONGTI, Pt(10.5), True)
    set_cell_shading(row.cells[0], 'E8F0FE')
    if len(row.cells) > 1:
        set_cell_text(row.cells[1], val, FONT_SONGTI, Pt(9), False, WD_ALIGN_PARAGRAPH.LEFT)
        row.cells[1].merge(row.cells[3])

doc.add_page_break()

print("第一部分完成，开始第二部分...")

# ============================================================
# 第二部分：参赛项目介绍
# ============================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('第二部分：参赛项目介绍')
run.font.name = FONT_HEITI
run.font.size = Pt(16)
run.font.bold = True
run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_HEITI)

add_empty_line()

# ---- 一、项目概述 ----
add_heading1('一、项目概述')

add_heading2('（一）项目背景（限500字）')

background_text = (
    '当前，我国农业正由传统经验驱动向数据智能驱动加速转型。国家《"十四五"全国农业农村信息化发展规划》'
    '《数字乡村发展行动计划》等政策明确提出，要加快智慧农业建设，推动物联网、大数据、人工智能与农业生产深度融合。'
    '然而，在实际生产过程中，大多数农户、合作社和农业园区仍普遍面临四大核心痛点：'
    '一是感知稀疏化——高精度土壤传感器价格较高（单套数千元），百亩田块若按高密度布点投入动辄数十万元，'
    '多数场景仅能部署极少量传感器，形成"点位正常、局部异常"的感知盲区；'
    '二是决策黑箱化——纯数据驱动的AI模型缺乏可解释性，极端天气下易误判，农户不敢采纳；'
    '三是控制粗放化——灌溉施肥普遍采用"大水大肥、全域均一"模式，我国农田灌溉水有效利用系数仅0.568，'
    '远低于发达国家0.7-0.8的水平；四是系统割裂化——监测、灌溉、农事记录等系统往往来自不同厂商，'
    '数据不互通、任务不闭环。'
    '与此同时，国产操作系统OpenHarmony与信创生态的快速发展，为农业数字化系统自主可控提供了新的技术路径。'
    '本项目"沃野智兴——端云协同智慧农业决策系统"正是为解决上述痛点而提出，'
    '旨在通过国产化技术底座和AI算法创新，实现低成本、全闭环、可解释的智慧农业解决方案，'
    '助力我国从传统农业向数据驱动的精准农业转型。'
)
add_para(background_text)

add_heading2('（二）应用场景（限500字）')

scene_text = (
    '本项目面向现代农业生产场景，以国产化技术为底座，主要覆盖五大典型应用场景：'
    '一是高标准农田与规模化粮食种植——面向玉米、小麦等大田作物，提供土壤墒情监测、智能灌溉、变量施肥等服务，'
    '典型客户包括县级农业农村局、粮产区合作社；'
    '二是现代农业园区综合管控——实现园区内多田块、多设备、多人员、多任务的统一管理，'
    '典型客户为园区管委会和运营公司；'
    '三是温室大棚与设施农业——面向番茄、蔬菜、花卉等经济作物，实现温、光、湿、CO₂等环境因子的精细调控，'
    '典型客户包括设施农业基地和种苗公司；'
    '四是农业合作社与规模化农场——面向100-1000亩规模的经营主体，关注降本增效和标准化生产，'
    '典型客户为合作社理事长和家庭农场主；'
    '五是政府农业数字化治理——提供区域农业数据汇聚、生产过程追溯、项目验收支撑等服务，'
    '典型客户为农业农村局和乡村振兴局。'
    '服务对象涵盖种植户（决策者）、农场主、作业人员（执行者）、系统管理员（运维者）、政府与园区管理方（监管者）等多元角色，'
    '具备广泛的行业适配性与推广价值。'
)
add_para(scene_text)

add_heading2('（三）核心优势（限1000字）')

advantage_text = (
    '本项目"沃野智兴——端云协同智慧农业决策系统"面向现代农业生产场景，以国产化技术为底座，具备以下五大核心优势：\n\n'
    '1. 技术优势：自主研发MV_MRDMD稀疏传感数据重构算法与FNO物理代理预测模型，实现"低硬件成本→全场连续感知"'
    '"可解释物理约束→精准决策"。与同类产品相比，在同等传感器密度下，全场重构精度提升40%（R²=0.92-0.95）；'
    '在同等预测任务中，计算速度提升100倍以上（FNO对比传统数值模拟）。\n\n'
    '2. 国产化优势：基于OpenHarmony原生应用开发，适配国产移动终端、边缘网关与信创云环境，满足农业数据安全与自主可控要求。'
    '为农业信创提供首个完整的端云协同案例，全栈适配国产服务器、数据库及边缘设备，自主代码占比≥95%。\n\n'
    '3. 闭环优势：系统覆盖"感知—决策—控制—反馈"全链路，将环境监测、智能决策、设备执行、农事任务、数据报表整合在同一平台，'
    '杜绝"信息孤岛"。通过传感器→数据治理→空间重构→趋势预测→处方生成→任务派发→设备执行→结果反馈的全流程闭环，'
    '使每一项决策都能被追踪、验证和优化。\n\n'
    '4. 成本优势：通过MV_MRDMD算法，相同田块所需传感器数量减少30%-50%，硬件投入大幅降低。'
    '以100亩大田为例，传统方案需部署20个土壤传感器（约8万元），本项目仅需10-12个（约4-5万元），降幅近一半。'
    '单亩年服务成本可控制在200元以内，真正实现让中小农户"用得起"。\n\n'
    '5. 易用性优势：移动端采用卡片化界面、大字号、强对比设计，支持语音输入、拍照打卡、任务提醒等功能，'
    '使零基础的农户经过30分钟培训即可独立使用。系统适配户外强光、弱网等田间实际环境。\n\n'
    '与国内外同类解决方案相比，本项目以"低成本硬件+高精度算法+国产化底座+全链路闭环"形成差异化竞争力，'
    '既区别于纯数据采集的简单物联网平台，又区别于依赖昂贵硬件的精准农业方案，'
    '在技术先进性、经济可行性和生态安全性之间取得了良好平衡，具有显著的创新性、有效性和可推广性。'
)
add_para(advantage_text)

doc.add_page_break()

# ---- 二、解决方案 ----
add_heading1('二、解决方案')

# (一) 数据要素基础
add_heading2('（一）数据要素基础（限3000字）')

data_foundation = (
    '1. 数据来源范围与渠道\n\n'
    '本项目的数据来源涵盖土壤、气象、设备、农事、作物五大维度，通过传感器自动采集、API接口对接、移动端主动录入、'
    '图像智能识别、设备状态自动上报五种技术手段实现多源数据的汇聚。具体而言：\n'
    '（1）土壤数据：通过土壤多参数传感器（水分、温度、电导率、NPK），每15-30分钟采集一次，单田块年数据量约17,500-35,000条。\n'
    '（2）气象数据：通过小型气象站（空气温湿度、风速风向、降雨量、光照、大气压）每小时采集一次，并结合和风天气、'
    '国家气象信息中心等第三方API获取未来72小时天气预报，年数据量约8,760条（自采）+API调用。\n'
    '（3）设备数据：智能阀门、水泵、网关、控制器的心跳包与事件数据，每分钟心跳+事件触发，年数据量约50万条。\n'
    '（4）农事数据：作业人员通过OpenHarmony手机端以文字、图片、语音、定位等方式提交任务反馈，年数据量约100-300条/田块。\n'
    '（5）作物数据：通过人工录入和图像识别（ResNet/CNN模型），获取品种、播种日期、生育阶段、株高、病虫害类型等信息，'
    '年数据量约20-50条/季。\n\n'
    '2. 数据作用与价值体现\n\n'
    '数据在本项目中扮演核心生产要素的角色，其价值体现在三个层面：\n'
    '（1）驱动智能决策：土壤、气象、作物数据经过MV_MRDMD空间重构和FNO物理预测后，直接生成灌溉处方、施肥建议和风险预警，'
    '使"经验种地"升级为"数据种地"。\n'
    '（2）支撑模型迭代：随着接入田块数量增加和时间积累，跨区域、多年份、多作物的数据集将成为模型持续优化的核心资产，'
    '形成"数据越多→模型越准→用户越多→数据更多"的正向飞轮效应。\n'
    '（3）赋能产业链：脱敏后的聚合数据可服务于设备厂商（分析设备故障模式）、农资企业（指导精准营销）、'
    '保险金融机构（辅助保险定价和信用评估），实现数据要素的跨领域流通与价值释放。\n\n'
    '3. 数据跨企业流通与共享\n\n'
    '平台设计了明确的数据资产确权规则：原始数据所有权归客户（农户/园区/政府），'
    '经平台算法加工后的衍生数据（如处方图、分析报告）知识产权由平台与客户共有，'
    '脱敏后的聚合统计数据平台拥有使用权。在数据共享方面，采用"数据不出域"的策略：'
    '多农场之间通过联邦学习方案交换模型梯度而非原始数据，既保护隐私又提升模型泛化能力。'
    '未来可探索与农业大数据交易所合作，在合规前提下进行数据资产登记、评估与交易，'
    '构建"数据—知识—决策—收益"的闭环。\n\n'
    '4. 数据维度与完整性\n\n'
    '项目融合了环境维度（土壤、气象）、生物维度（作物品种、生育阶段）、管理维度（农事操作、灌溉施肥记录）、'
    '设备维度（运行状态、能耗）和经济维度（投入产出、产量品质）五大维度的数据，形成了多维立体的农业数据画像。'
    '数据采集频率从分钟级（传感器）到季节级（作物），覆盖时间尺度广，能够支撑从实时告警到季度分析、年度规划的多层次决策需求。'
    '传感器布点依据MV_MRDMD算法优化，确保关键位置覆盖，减少空间代表性误差；'
    '数据上报设置时间戳校验与顺序号，防止乱序和丢包，保证数据完整性≥98%。'
)
add_para(data_foundation)

doc.add_page_break()

# (二) 技术路线
add_heading2('（二）技术路线（限4000字）')

tech_route = (
    '1. 技术架构\n\n'
    '本项目采用"端—云—田"三层协同架构，自下而上分为端侧OpenHarmony应用层、云端业务服务与算法引擎层、'
    '物联网感知与执行设备层，并辅以数据与安全支撑体系。\n\n'
    '（1）端侧OpenHarmony应用层：基于OpenHarmony API 9+，使用ArkTS/ArkUI技术栈开发原生移动应用，'
    '提供农场全景驾驶舱、田块数字孪生详情、设备控制、任务管理、AI农技问答等核心功能。'
    '支持离线缓存、弱网同步、蓝牙配网、语音输入等田间实用特性。'
    '界面设计强调大字号、强对比、卡片化信息和少步骤操作，适合户外强光、弱网环境使用。\n\n'
    '（2）云端业务服务与算法引擎层：采用Spring Boot微服务架构，集成用户认证（JWT+RBAC）、权限管理、设备管理、'
    '规则引擎、数据治理、MV_MRDMD重构服务、FNO预测服务、RAG知识库等模块。'
    '支持千台设备并发接入，核心API响应≤1秒。数据存储采用混合策略：时序数据库TDengine存储传感器和设备状态数据'
    '（高压缩比90%以上，百万级数据点聚合<100ms），MySQL存储业务数据，MinIO/OSS存储图片和文件，'
    'Milvus向量数据库存储农技知识库文本向量用于RAG快速检索。\n\n'
    '（3）物联网感知与执行设备层：包括土壤多参数传感器（水分、温度、电导率、NPK）、小型气象站（空气温湿度、风速风向、'
    '雨量、光照）、智能阀门/水泵控制器、边缘网关等设备。通信方式支持LoRa（长距离低功耗）、4G、Wi-Fi、NB-IoT。'
    '设备侧通过Modbus RTU、RS485、SDI-12等协议读取传感器数值，经LoRa/4G网关汇聚后，采用MQTT协议（QoS=1）上报至云端。'
    '边缘网关具备断网续传和本地缓存能力，确保田间复杂网络环境下的数据连续性。\n\n'
    '三层之间通过标准化RESTful API、MQTT消息队列、设备协议适配层实现双向协同，形成"端侧可操作、云侧可推演、田间可执行"的产品架构。\n\n'
    '2. 数据服务功能\n\n'
    '（1）数据采集与汇聚服务：支持五种以上采集方式（传感器自动采集、API对接、移动端录入、图像识别、设备心跳），'
    '覆盖五类数据源，形成全维度农业生产数据集。\n'
    '（2）数据清洗与治理服务：建立缺失值线性插补/模型补全、离群值暂存告警、重复数据自动去重、乱序数据时序重排等清洗规则，'
    '确保数据质量。建立统一的标签体系（田块标签、作物标签、设备标签、农事标签、数据质量标签），实现跨田块、跨作物、跨区域分析。\n'
    '（3）稀疏数据空间重构服务：基于MV_MRDMD算法，将点状传感器数据转化为面状连续热力图，'
    '在传感器数量减少30%-50%的条件下，实现全场状态R²>0.92的高精度重构。\n'
    '（4）智能预测与处方生成服务：基于FNO物理代理模型，快速推演未来24-72小时土壤水盐运移趋势，'
    '结合作物需水规律和天气预测，生成分区、分时、分量的灌溉施肥处方建议。\n'
    '（5）AI农技问答服务：基于RAG+大语言模型，结合农业知识库、病虫害图谱和田块实时数据，'
    '为农户提供可解释的农技建议。\n'
    '（6）数据可视化与报表服务：提供环境趋势图、设备运行统计、农事执行报表、投入产出分析、'
    '生产档案追溯等功能，支持PDF/Excel导出和项目验收材料生成。\n\n'
    '3. 数据服务及产品效能\n\n'
    '（1）感知效能：MV_MRDMD重构精度R²=0.92-0.95（5传感器→全场），传感器需求量减少30%-50%。\n'
    '（2）预测效能：FNO未来24h/48h/72h预测MRE分别为6.8%/8.1%/9.3%，计算速度较传统数值模拟提升100倍以上。\n'
    '（3）控制效能：灌溉节水20%-30%，施肥节肥15%-25%，设备指令响应时延<5秒。\n'
    '（4）系统效能：支持1000+设备并发接入，核心API响应≤1秒，时序数据聚合查询<100ms（百万级数据点），系统可用性≥99.5%。\n'
    '（5）AI服务效能：基于RAG知识增强的农技问答服务，结合农业知识库、病虫害图谱和田块实时数据，为农户提供可解释的农技建议。\n'
    '（6）数据效能：数据完整率≥98%，异常数据检出率≥90%，依托TDengine压缩技术，年存储成本可控。'
)
add_para(tech_route)

doc.add_page_break()

# (三) 数据治理
add_heading2('（三）数据治理（限3000字）')

data_gov = (
    '1. 数据标准化管理\n\n'
    '（1）数据标准体系：平台建立了统一的农业数据标准，包括数据命名规范、数据类型定义、计量单位统一、'
    '编码规则标准化等。田块采用"省-市-县-镇-村-田块编号"六级编码，设备采用"类型-厂商-型号-序号"编码规则，'
    '农事操作采用标准分类代码（灌溉/施肥/打药/除草/采收）。\n'
    '（2）数据标签体系：建立五类标签体系——田块标签（土壤类型、面积、地理位置、灌溉方式）、作物标签（品种、种植密度、'
    '生育阶段）、设备标签（设备类型、厂商、型号、通信协议、安装位置坐标）、农事标签（作业类型、操作人员、耗时、投入品用量）、'
    '数据质量标签（正常、插补、人工校准、可疑）。标签体系支持跨田块、跨作物、跨区域的统一分析。\n'
    '（3）数据版本管理：对于模型训练、配方调整等关键场景，支持数据回溯和时间旅行。'
    '每次模型迭代或算法更新时，冻结当时的输入数据集版本号，确保结果可复现。'
    '所有原始数据（RAW层）永久保存，清洗后的数据（CLEAN层）和聚合特征数据（FEATURE层）分层存储。\n\n'
    '2. 数据伦理治理\n\n'
    '（1）严格遵守《数据安全法》《个人信息保护法》，采集用户数据前需授权同意。\n'
    '（2）对个人身份信息（手机号、身份证）与农业生产数据分离存储，敏感数据（经纬度、农户姓名）采用字段级AES-256加密。\n'
    '（3）若向第三方提供脱敏后的统计数据（如区域平均用水量），需经过数据脱敏处理（去除田块精确坐标、农户标识）。\n\n'
    '3. 数据全生命周期管理\n\n'
    '（1）采集阶段：传感器布点依据MV_MRDMD算法优化，确保关键位置覆盖；数据上报设置时间戳校验与顺序号，防止乱序和丢包；'
    '图像上传前进行压缩（最大2MB）和格式统一（JPEG/PNG）；对异常突变值暂存并标记，待人工或自动校准。\n'
    '（2）存储阶段：采用混合存储策略——TDengine存储时序数据（高压缩比90%以上），MySQL存储业务数据（主从复制+每日全量备份），'
    'MinIO/OSS存储图片、语音和报表文件（按田块+日期分目录，设置生命周期策略：原始数据保留3年，处理后缩略图保留1年）。\n'
    '（3）处理阶段：建立完整的数据清洗规则（缺失值插补、离群值标记、重复数据去重、乱序数据重排），'
    '所有清洗操作记录日志，确保数据处理过程可追溯。\n'
    '（4）应用阶段：建立数据质量对业务影响的量化模型，'
    '设定年度数据质量目标（综合得分≥96%，因数据质量导致的业务损失不超过总收入的0.5%）。\n\n'
    '4. 数据安全运营\n\n'
    '详见（五）安全保障章节。'
)
add_para(data_gov)

doc.add_page_break()

# (四) 机制创新与模式创新
add_heading2('（四）机制创新与模式创新（限3000字）')

innovation = (
    '1. 技术创新机制\n\n'
    '（1）"数据+物理"双核驱动创新：区别于纯数据驱动的黑箱AI方案和纯物理模型的传统方法，'
    '本项目首创"数据核（MV_MRDMD）+物理核（FNO）"双核驱动架构。数据核实现"看清当前"——'
    '通过稀疏传感数据重构田块当前空间状态；物理核实现"推演未来"——通过FNO预测未来环境变化和作物需求。'
    '二者协同使系统兼具数据驱动的灵活性和物理机理的可解释性，在极端天气等异常场景下依然保持决策可靠性。\n'
    '（2）"感知—决策—控制—反馈"全链路闭环创新：项目不是将监测、决策、执行割裂处理，'
    '而是将传感器采集→数据清洗→空间重构→趋势预测→处方生成→任务派发→设备执行→结果反馈整合为统一闭环。'
    '每次设备执行后的结果回流用于模型校正，形成"越用越准"的持续优化机制。\n'
    '（3）OpenHarmony国产化技术路径创新：基于OpenHarmony原生应用构建农业操作入口，'
    '利用其分布式能力和设备协同能力，为多终端、多设备农业场景提供统一操作体验，是国内首个完整的OpenHarmony智慧农业端云协同案例。\n\n'
    '2. 数据开发模式创新\n\n'
    '（1）"算法替代硬件"的数据价值释放模式：传统方案要求高密度传感器部署才能获得完整农田状态，'
    '本项目通过MV_MRDMD算法以软件能力弥补硬件不足，在传感器数量减少30%-50%的条件下实现相近的全场感知精度，'
    '大幅降低了智慧农业的硬件门槛。这一模式使数据要素的价值释放不再受硬件成本的制约，具有极强的可复制性和普惠性。\n'
    '（2）"联邦学习+数据不出域"的隐私保护数据共享模式：在多农场之间采用联邦学习方案交换模型梯度而非原始数据，'
    '既保护各农场的数据隐私，又实现模型泛化能力的持续提升，为农业数据要素的跨主体流通提供了安全合规的技术路径。\n'
    '（3）"数据分层确权+多级变现"的数据资产化模式：明确了原始数据（归客户）、衍生数据（共有）、'
    '聚合数据（平台使用权）的三层确权体系，并构建了从标准数据报告到定制化分析、数据API服务、数据产品化的多级变现路径，'
    '为农业数据资产化提供了清晰的商业模式。\n\n'
    '3. 产品与服务创新\n\n'
    '（1）分级产品体系创新：针对不同规模和需求的客户，设计"基础监测版—标准决策版—专业数字孪生版"三级产品，'
    '覆盖从中小农户（年费数百元）到大型园区（项目制定制）的全客群，实现智慧农业服务的分层普惠。\n'
    '（2）以"田块"为中心的服务模式创新：区别于以设备或传感器为展示对象的传统农业物联网平台，'
    '本项目以"田块"作为最小管理单元，将同一地块的环境数据、土壤状态、作物信息、设备布局、农事任务、历史记录和AI建议统一组织，'
    '形成可持续更新的田块数字画像，更加符合农业生产的实际管理逻辑。\n\n'
    '4. 数据流通机制创新\n\n'
    '（1）设备厂商数据反馈机制：将设备运行数据报表明细提供给设备厂商，帮助分析设备故障模式、优化产品设计，'
    '形成"使用方→平台→设备方"的数据流通闭环。\n'
    '（2）产业链数据协同机制：在脱敏和授权前提下，向农资企业、保险机构、科研单位开放数据接口，'
    '促进农业数据在产业链上下游的流通与共享，形成多方共赢的数据生态。'
)
add_para(innovation)

doc.add_page_break()

# (五) 安全保障
add_heading2('（五）安全保障（限1000字）')

security = (
    '1. 安全策略\n\n'
    '本项目从数据采集、传输、存储、处理到销毁的全生命周期建立安全防线。'
    '安全策略覆盖物理安全、网络安全、主机安全、应用安全和数据安全五个层面，遵循"最小权限原则"和"默认安全原则"。'
    '所有安全控制措施与等保二级/三级要求对齐，并根据农业数据特性增加了"数据不出域"和"字段级加密"等专项措施。\n\n'
    '2. 安全技术\n\n'
    '（1）传输安全：全链路采用HTTPS/TLS 1.2+加密通信，MQTT over TLS保障设备数据上行安全，符合国家商用密码要求。\n'
    '（2）存储安全：用户密码采用bcrypt哈希加盐存储；敏感数据（如经纬度、农户姓名）采用字段级AES-256加密，'
    '密钥与数据分离管理；数据库每日全量备份+实时增量备份，异地灾备至少两份，RPO≤1小时，RTO≤4小时。\n'
    '（3）访问控制：采用RBAC角色权限模型，结合Spring Security实现接口级权限校验；'
    '按用户角色和数据级别实现细粒度授权（L1公开/L2内部/L3敏感/L4高度敏感四级数据分类），'
    '每用户仅可访问授权田块和功能。\n'
    '（4）操作审计：所有增删改查关键操作记录日志（操作人、时间、IP、操作内容），日志不可篡改，保存至少1年。\n'
    '（5）防攻击措施：部署Web应用防火墙（WAF）、DDoS防护、接口限流、SQL注入拦截、XSS防护等。\n'
    '（6）物联网安全：设备接入采用安全认证机制，固件OTA升级支持签名校验，防止设备被恶意劫持或篡改。\n'
    '（7）数据脱敏与匿名化：对外提供统计数据时自动进行脱敏处理，去除田块精确坐标、农户标识等可关联信息。\n\n'
    '3. 安全认证与合规\n\n'
    '（1）系统按照等保二级/三级要求进行安全设计和自评，后续将委托专业测评机构进行等保测评。\n'
    '（2）严格遵守《网络安全法》《数据安全法》《个人信息保护法》等法律法规。\n'
    '（3）建立数据安全事件应急响应预案，明确安全事件的发现、定级、处置、通报和复盘流程。\n'
    '（4）定期进行安全漏洞扫描和渗透测试，及时修复安全风险。\n'
    '（5）关键操作和重要数据节点引入区块链存证思路，对农事任务、设备控制、施肥灌溉记录、检测数据和追溯信息进行可信记录，'
    '增强数据的不可篡改性和可审计性。'
)
add_para(security)

doc.add_page_break()

# ---- 三、应用成效 ----
add_heading1('三、应用成效（限5000字）')

add_heading2('（一）需求痛点')

pain_points = (
    '本项目精准切中我国农业生产领域的四大核心痛点：\n\n'
    '1. 感知稀疏化——传感器成本高导致感知盲区\n'
    '高精度土壤传感器单套价格较高，百亩田块若按高密度布点投入较大，'
    '中小农户和合作社难以承受。受成本限制，多数场景仅能部署极少量传感器，形成"点位正常、局部异常"的严重感知盲区，'
    '无法为精准灌溉施肥提供可靠的数据支撑。\n\n'
    '2. 决策黑箱化——AI建议缺乏可解释性导致信任缺失\n'
    '纯数据驱动的AI模型虽然能从历史数据中学习规律，但在极端天气（持续干旱、突发暴雨）下容易出现误判，'
    '更关键的是无法解释"为什么给出这个建议"，导致农户不敢采纳。在农业领域，一次错误的灌溉/施肥决策可能导致整季作物减产甚至绝收，'
    '因此决策的可解释性和可靠性远比"黑箱准确率"重要。\n\n'
    '3. 控制粗放化——大水大肥模式造成资源浪费与面源污染\n'
    '灌溉施肥普遍采用"大水大肥、全域均一"模式，无视田块内部土壤水分和养分的空间差异。'
    '我国农田灌溉水有效利用系数仅0.568，远低于发达国家0.7-0.8的水平；'
    '过量施肥不仅增加成本，还导致严重的农业面源污染和土壤退化。\n\n'
    '4. 系统割裂化——信息孤岛导致管理效率低下\n'
    '市场上监测系统、灌溉控制器、农事记录APP、报表工具往往来自不同厂商，数据不互通、任务不闭环。'
    '农场主需要切换多个平台才能完成一天的管理工作，效率低下且难以追溯。对于需要项目验收的政府示范项目而言，'
    '系统割裂意味着数据收集和报告编写成本极高。\n\n'
    '上述四大痛点的普遍性——几乎存在于所有未完成数字化转型的农业生产场景中——使得本项目的解决方案具有广阔的市场空间和强烈的现实需求。'
)
add_para(pain_points)

add_heading2('（二）质效提升成效')

quality_effect = (
    '1. 降本成效\n\n'
    '（1）硬件成本降低：通过MV_MRDMD稀疏传感重构算法，相同田块面积所需传感器数量减少30%-50%。'
    '以100亩大田为例，传统方案需部署20个土壤传感器（约8万元），本项目仅需10-12个（约4-5万元），降幅约50%。\n'
    '（2）水肥成本降低：精准灌溉使灌溉用水节省20%-30%，以100亩大田年用水18,000m³计，节水4,500m³（按0.10元/m³计约450元）；'
    '精准施肥使化肥用量减少15%-20%，以100亩年用肥5,000kg计，节肥1,000kg（约3,750元）。\n'
    '（3）人工成本降低：通过远程控制、自动任务派发和设备联动，人工巡田和开关阀门时间减少30%，'
    '以100亩年人工15工日/亩计，节省5工日/亩（按120元/工日计，约60,000元）。\n\n'
    '2. 提效成效\n\n'
    '（1）决策效率提升：农场全景驾驶舱集成田块健康、告警、任务等关键信息，'
    '使农户可快速掌握全农场运行状态，较传统逐块巡田方式显著提高效率。\n'
    '（2）执行效率提升：农事任务全周期数字化管理，从口头派工升级为线上派发、实时跟踪、反馈闭环，'
    '任务完成率和执行标准化程度明显提高。\n'
    '（3）AI服务响应效率：AI农技问答基于RAG知识库和大语言模型，可即时给出专业建议，'
    '较传统等待农业专家现场诊断大幅缩短响应时间。\n'
    '（4）数据查询效率：环境趋势、设备运行、农事执行等报表一键生成，'
    '较传统人工统计大幅提升效率。\n\n'
    '3. 增质成效\n\n'
    '（1）决策质量提升：可解释的物理约束与数据驱动的决策模式相结合，'
    '比纯经验决策更准确，比纯数据驱动方案在极端天气场景下更稳健。\n'
    '（2）作物品质提升：通过精准水肥管理减少作物水肥胁迫，提高生长一致性和商品率。'
    '以设施番茄为例，裂果率可从15%降至8%以下（数据来源：源文档案例二）。\n'
    '（3）管理质量提升：全过程数字化留痕使农事操作可追溯、可复盘、可优化，满足农产品质量追溯和绿色认证要求。\n\n'
    '4. 数据赋能价值体现\n\n'
    '（1）从数据到决策：环境传感器数据→MV_MRDMD空间重构→FNO趋势预测→智能处方生成→设备执行，'
    '每一步都将原始数据提升为更有价值的决策信息。\n'
    '（2）从单点到全局：稀疏点状数据→连续空间场→田块数字孪生→区域农业数据一张图，'
    '数据聚合层次越高，管理和决策价值越大。\n'
    '（3）从当前到未来：实时监测数据+历史趋势+物理模型→未来24-72小时预测→前瞻性管理，'
    '使农业生产从"被动应对"升级为"主动管理"。'
)
add_para(quality_effect)

add_heading2('（三）经济社会效益')

econ_social = (
    '1. 经济效益\n\n'
    '（1）对农户/合作社的经济效益（以100亩大田作物为例）：\n'
    '软硬件一体化首年投入约2万元；后续年度服务费约0.8-1万元/年。\n'
    '年节约/增收约8.93万元，包含：节水4,500m³（450元）、节肥1,000kg（3,750元）、节省人工500工日（60,000元）、'
    '小麦增产5,000kg（11,900元）、玉米增产6,000kg（13,200元）。\n'
    '投资回收期≈2.7个月，3年累计净收益约23.19万元。\n'
    '不同规模效益——50亩：年增收约4.47万元，投资回收期2.7个月；500亩：年增收约44.65万元；1,000亩：年增收约89.30万元。\n'
    '即使在粮价下跌10%且系统采纳率仅70%的最不利组合下，农户依然能在5.4个月内回本，年收益仍达4.48万元。\n\n'
    '（2）对项目企业的经济效益：\n'
    '预计三年收入——2026年120万元、2027年260万元、2028年420万元，三年合计800万元。\n'
    '其中SaaS软件订阅250万元、软硬件一体化项目420万元、数据增值服务100万元、技术授权30万元。\n'
    '预计第三年实现净利润65万元，净利率15.5%，收入年增长率分别为116.7%和61.5%。\n\n'
    '（3）对社会宏观的经济效益（推广至10万亩）：\n'
    '年节水量450万立方米，年化肥减量800-1,000吨，年CO₂减排1,000-1,200吨，年生态经济效益约499万元。\n'
    '增产粮食约1,100万公斤，新增产值约2,530万元/年，节省成本约1,150万元/年，合计为区域农业增加经济收益约3,680万元/年。\n\n'
    '2. 社会效益\n\n'
    '（1）助力农业现代化转型：将传统经验种植升级为数据驱动精准农业，提升农业生产效率和管理水平。\n'
    '（2）推动智慧农业普惠化：通过低成本算法替代高密度硬件，让中小农户也能用得起智慧农业系统，缩小数字鸿沟。\n'
    '（3）促进农业绿色低碳发展：精准水肥管理减少资源浪费和面源污染，符合国家"双碳"目标和绿色农业政策。\n'
    '（4）支撑乡村振兴战略：项目落地可培养一批懂数字技术的"新农人"，带动本地化就业（每10万亩需20-30名运维人员），'
    '提升区域农业品牌价值。\n'
    '（5）国产化示范效应：基于OpenHarmony的完整农业解决方案，为国内信创产业在农业领域的应用提供宝贵经验和可复制的技术路径。'
)
add_para(econ_social)

doc.add_page_break()

# ---- 四、商业模式 ----
add_heading1('四、商业模式（限5000字）')

add_heading2('（一）推广示范价值')

promo_value = (
    '1. 市场潜力与成长性分析\n\n'
    '（1）总体潜在市场（TAM）：我国智慧农业市场规模从2017年387.74亿元增至2024年约1,000亿元，年复合增长率约15%。'
    '其中，农业物联网、智能灌溉、数字农场、农业AI服务等与项目直接相关的细分市场合计约300-400亿元。\n'
    '（2）可服务市场（SAM）：高标准农田——全国每年新建及改造提升高标准农田约4,500万亩，'
    '要求配套信息化设施，按每亩50-100元估算，年市场规模约22.5-45亿元。现代农业园区——全国超3,000个，'
    '每个数字化改造预算约50-200万元，市场规模15-60亿元。规模化农场与合作社——全国超200万家，'
    '按10%渗透率、每户年服务费2,000元估算，年市场规模约40亿元。\n'
    '（3）初期可获得市场（SOM）：聚焦山西省及周边（河北、河南、山东），山西省现有高标准农田面积约2,000万亩，'
    '现代农业园区超100个，合作社超10万家。预计第一年可获得订单约120万元，第三年可达500-800万元。\n\n'
    '2. 可复制性与可推广性\n\n'
    '（1）技术可复制：MV_MRDMD和FNO等核心算法具有跨区域、跨作物、跨气候条件的泛化能力，'
    '仅需少量本地数据微调即可适配新场景。标准化API和设备接入协议使系统可快速接入不同厂商的传感器和执行设备。\n'
    '（2）部署可复制：已形成标准化的部署流程、设备清单、培训手册和验收模板，'
    '新田块的从签约到上线可实现快速部署。\n'
    '（3）商业模式可复制："标杆示范→区域复制→生态拓展"三级推广路径，配合"基础版/标准版/专业版"分级产品，'
    '可灵活适配不同地区和不同规模客户的需求。\n\n'
    '3. 数据治理标准推广水平\n\n'
    '（1）项目建立的数据采集标准、数据质量标准、数据标签体系和数据分级分类方案，'
    '具备向行业标准和团体标准升级的潜力，可推动农业数据治理的规范化和标准化。\n'
    '（2）基于OpenHarmony的设备接入协议和数据交换格式，可为农业物联网设备互联互通提供参考标准。\n'
    '（3）项目形成的"数据不出域"联邦学习方案和"数据分层确权"机制，'
    '为农业数据要素的安全流通提供了可参考的制度设计。\n\n'
    '4. 数据流通生态构建水平\n\n'
    '（1）向上连接：对接和风天气、国家气象信息中心等数据提供方，未来可接入农业大数据交易所。\n'
    '（2）向下连接：适配多个厂商的传感器、智能阀门、水泵、网关等设备，逐步形成设备接入标准。\n'
    '（3）横向连接：通过开放API和数据接口，可连接农资电商、农业保险、质量追溯、碳交易等平台。\n'
    '（4）生态激励：通过数据增值服务（标准数据报告、定制化分析、数据API）为生态参与方创造直接经济价值。'
)
add_para(promo_value)

add_heading2('（二）模式可持续性')

sustainability = (
    '1. 市场策略\n\n'
    '（1）分级定价策略：基础监测版低价甚至免费（仅收少量运维费）吸引用户，快速铺开覆盖面；'
    '标准决策版按亩收费（预估30-50元/亩/年），面向合作社和中小农场；专业数字孪生版及政务版项目制报价（20-40万元/项目），'
    '面向大型园区和政府项目。通过低门槛基础版获客，再通过增值功能向标准版和专业版转化。\n'
    '（2）渠道策略：采用"政府项目渠道+园区合作社渠道+设备厂商渠道+高校科研渠道"四轮驱动。'
    '优先通过高标准农田建设、数字乡村等政府项目切入；与现代农业园区和合作社联合会建立合作，发展代理商；'
    '与传感器、水肥一体机等设备厂商实现"硬件+平台"捆绑销售；联合高校和农科院开展技术示范增强品牌信任。\n'
    '（3）推广路径：采用"标杆示范（1-2年）→区域复制（3-5年）→全国推广（5年以上）"三级推进节奏。'
    '第一阶段在山西文水县、太谷区打造1-2个高质量示范点；第二阶段将样板模式快速复制到华北粮食主产区（河北、河南、山东），'
    '目标服务面积突破5万亩；第三阶段完成全国主要农业区域布局，目标服务面积突破百万亩。\n\n'
    '2. 数据来源可持续性\n\n'
    '（1）内生数据增长机制：随着接入田块数量增加和运行时间累积，平台自动沉淀的数据量呈指数级增长——'
    '每新增一个田块，不仅新增该田块的实时数据，还丰富了跨区域对比分析的维度。\n'
    '（2）数据网络效应：接入田块越多，跨区域、多年份、多作物的数据越丰富，模型预测越精准，平台对客户的价值越大，'
    '吸引更多客户接入——形成正向飞轮效应，客户迁移成本随数据沉淀逐渐增高。\n'
    '（3）数据质量持续改善：通过数据质量管理指标体系（完整性、准确性、及时性、一致性、唯一性、有效性六维度）'
    '和自动化监控告警机制，确保数据质量不随规模扩大而下降。\n\n'
    '3. 盈利模式及稳定性\n\n'
    '（1）多元化收入结构：SaaS软件订阅（提供持续稳定现金流）、软硬件一体化项目（承担早期现金流和标杆案例建设）、'
    '数据增值服务（随数据积累逐步放量，利润率较高）、技术授权（后期生态扩展储备）四大收入来源形成互补，'
    '降低单一收入来源的波动风险。\n'
    '（2）成本边际递减：核心算法和平台一旦开发完成，新增客户的边际服务成本较低（主要是云资源和运维），'
    '随着客户规模扩大，综合毛利率将从2026年的51.7%提升至2028年的58.3%。\n'
    '（3）客户黏性：农业生产数据具有长期累积价值，客户使用时间越长，田块数字孪生体越精确，迁移成本越高。'
    '客户黏性随数据积累持续增强。\n\n'
    '4. 新产品新业态培育\n\n'
    '（1）农业数据资产交易：随着数据资产入表政策的推进，可为客户提供数据资产评估、数据资产确权登记等增值服务。\n'
    '（2）碳汇计量与交易：基于精准水肥管理数据，为农业碳减排量提供可信计量，对接碳交易市场。\n'
    '（3）农业AI模型市场：将沉淀的作物生长模型、病虫害识别模型、产量预测模型等封装为标准化AI模型产品，面向行业开放。\n'
    '（4）农田数字孪生操作系统：远期升级为连接农田数据、智能模型、农事任务、设备执行和产业服务的农业数字基础设施。\n\n'
    '5. 成本收入测算\n\n'
    '详见第三部分（三）经济社会效益中的经济效益测算。项目预计2026年收入120万元、成本费用98万元、净利润-36万元'
    '（首年投入研发和市场推广较多）；2027年收入260万元、净利润11万元（实现盈亏平衡）；'
    '2028年收入420万元、净利润65万元（净利率15.5%）。首轮融资100万元，期末现金余额充裕，财务稳健可持续。'
)
add_para(sustainability)

doc.add_page_break()

# ---- 五、附件 ----
add_heading1('五、附件')

add_heading2('1. 知识产权情况')

ip_text = (
    '（1）专利情况（已申请/拟申请）：\n'
    '专利数量：1个（发明专利草案）\n'
    '① 基于MV_MRDMD的稀疏传感器农田土壤状态重构方法——（申请中）\n\n'
    '（2）软件著作权情况：\n'
    '软著数量：4个\n'
    '① 沃野智兴智慧农业决策系统V1.0——（已登记）\n'
    '② 沃野智兴农田数字孪生管理平台V1.0——（已登记）\n'
    '③ ——（已登记）\n'
    '④ ——（已登记）\n\n'
    '（3）其他知识产权：\n'
    '测试报告3份（MV_MRDMD重构精度测试报告、FNO预测准确性测试报告、端云协同稳定性测试报告）'
)
add_para(ip_text)

add_heading2('2. 合同情况')

contract_text = (
    '① 山西文水高标准农田示范区智慧农业系统建设合同——合同额15万元——实施期：2025年6月至今（已达成合作，建设中）\n'
    '② 某现代农业产业园温室番茄数字孪生项目——（规划中，预计合同额20万元）\n'
    '③ 中北大学软件学院重点实验室科研验证项目——已完成，形成测试报告3份'
)
add_para(contract_text)

add_heading2('3. 其他证明材料')

other_docs = (
    '① 参赛单位基本资质证明（事业单位法人证书等）\n'
    '② 申报主体责任声明\n'
    '③ 项目系统演示视频及产品解决方案说明文档\n'
    '④ 高校科研验证测试报告3份\n'
    '⑤ 软著登记证书2份\n'
    '⑥ 团队核心成员资质证明（学历、职称、获奖证书等）\n'
    '⑦ 已达成合作的山西文水高标准农田示范区项目证明'
)
add_para(other_docs)

# ============================================================
# 保存文档
# ============================================================
print("正在保存文档...")
doc.save(OUTPUT_FILE)
print(f"[SUCCESS] 申报书生成完成：{OUTPUT_FILE}")
print(f"   项目名称：{PROJECT_NAME}")
print(f"   团队名称：{TEAM_NAME}")
print(f"   参赛单位：{ORG_NAME}")
