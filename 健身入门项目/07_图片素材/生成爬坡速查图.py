# -*- coding: utf-8 -*-
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


BASE = Path(__file__).resolve().parent
OUT_PATH = BASE / "跑步机爬坡减脂速查图.png"

W, H = 1440, 3050
BG = "#F6F4EE"
INK = "#1D2733"
MUTED = "#66737F"
CARD = "#FFFFFF"
LINE = "#DCE3DF"
GREEN = "#0F8B63"
TEAL = "#087E8B"
BLUE = "#2563A8"
NAVY = "#172235"
ORANGE = "#D97706"
RED = "#C9453C"
PINK = "#FBEAEA"
SKY = "#E8F2FB"
MINT = "#E7F5EF"
WARM = "#FFF3D9"
LILAC = "#EFEAFE"

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simhei.ttf",
    r"C:\Windows\Fonts\simsun.ttc",
]
BOLD_CANDIDATES = [
    r"C:\Windows\Fonts\msyhbd.ttc",
    r"C:\Windows\Fonts\simhei.ttf",
    r"C:\Windows\Fonts\msyh.ttc",
]


def first_existing(paths):
    for path in paths:
        if Path(path).exists():
            return path
    raise FileNotFoundError("No usable Chinese font found.")


FONT_PATH = first_existing(FONT_CANDIDATES)
BOLD_PATH = first_existing(BOLD_CANDIDATES)


def font(size, bold=False):
    return ImageFont.truetype(BOLD_PATH if bold else FONT_PATH, size)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

f_hero = font(90, True)
f_title = font(48, True)
f_h2 = font(38, True)
f_h3 = font(31, True)
f_body = font(29)
f_body_bold = font(29, True)
f_mid = font(25)
f_small = font(22)
f_micro = font(19)
f_number = font(52, True)
f_formula = font(30, True)


def round_rect(xy, radius, fill, outline=None, width=1):
    d.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def text_size(text, ft):
    box = d.textbbox((0, 0), str(text), font=ft)
    return box[2] - box[0], box[3] - box[1]


def wrap_text(text, ft, max_width):
    lines = []
    for para in str(text).split("\n"):
        if not para:
            lines.append("")
            continue
        line = ""
        for ch in para:
            cand = line + ch
            if d.textlength(cand, font=ft) <= max_width:
                line = cand
            else:
                if line:
                    lines.append(line)
                line = ch
        if line:
            lines.append(line)
    return lines


def draw_wrapped(text, x, y, max_width, ft=f_body, fill=INK, line_gap=9):
    for line in wrap_text(text, ft, max_width):
        d.text((x, y), line, font=ft, fill=fill)
        y += ft.size + line_gap
    return y


def draw_bullets(items, x, y, max_width, color=GREEN, ft=f_body, gap=12):
    for item in items:
        d.ellipse((x, y + 12, x + 14, y + 26), fill=color)
        y = draw_wrapped(item, x + 32, y, max_width - 32, ft, INK, 8)
        y += gap
    return y


def card(x, y, w, h, fill=CARD, radius=30, outline=LINE):
    round_rect((x, y, x + w, y + h), radius, fill, outline, 2)


def section_title(text, x, y, color=INK):
    d.text((x, y), text, font=f_title, fill=color)


def pill(text, x, y, fill, text_fill="#FFFFFF", ft=f_mid):
    tw, th = text_size(text, ft)
    pad_x, pad_y = 18, 8
    round_rect((x, y, x + tw + pad_x * 2, y + th + pad_y * 2 + 2), 22, fill)
    d.text((x + pad_x, y + pad_y - 1), text, font=ft, fill=text_fill)
    return x + tw + pad_x * 2


def stat_box(x, y, w, h, label, value, color, sub=None):
    card(x, y, w, h, "#FFFFFF", 26, LINE)
    round_rect((x, y, x + w, y + 18), 16, color)
    d.text((x + 24, y + 30), label, font=f_mid, fill=MUTED)
    d.text((x + 24, y + 62), value, font=f_number, fill=color)
    if sub:
        draw_wrapped(sub, x + 24, y + 120, w - 48, f_small, MUTED, 5)


# Header
d.rectangle((0, 0, W, 390), fill="#EAF1EB")
d.rectangle((0, 390, W, 610), fill=BG)
for offset, color in [(0, GREEN), (12, TEAL), (24, BLUE), (36, ORANGE)]:
    d.line((950, 100 + offset, 1265, 36 + offset), fill=color, width=8)
d.line((950, 230, 1280, 230), fill=NAVY, width=11)
d.ellipse((936, 214, 972, 250), fill=NAVY)
d.ellipse((1258, 214, 1294, 250), fill=NAVY)

d.text((76, 76), "跑步机爬坡减脂", font=f_hero, fill=INK)
d.text((82, 178), "三阶段训练速查｜12-15% 坡度方案", font=f_h2, fill=MUTED)
pill("起步 → 训练 → 恢复", 82, 242, GREEN)
pill("以心率和体感调节强度", 350, 242, BLUE)

# Main parameters
card(76, 430, 1288, 300, CARD, 36, LINE)
section_title("主训练参数", 116, 468, GREEN)
stat_box(116, 542, 275, 145, "坡度", "12-15%", GREEN)
stat_box(420, 542, 300, 145, "速度", "3.5-4.5", TEAL, "km/h")
stat_box(748, 542, 270, 145, "时间", "20-30", ORANGE, "分钟")
stat_box(1046, 542, 278, 145, "频率", "2-4", BLUE, "次/周")

# Three stages
card(76, 780, 1288, 500, CARD, 36, LINE)
section_title("一次训练的三个阶段", 116, 820, NAVY)
stage_y = 910
stages = [
    ("01", "起步", "5-8 分钟", "0%-5%", "3.0-4.0 km/h", "心率逐步上来，别直接上到15%。", GREEN, MINT),
    ("02", "训练", "20-30 分钟", "12%-15%", "3.5-4.5 km/h", "能说短句，呼吸可控；不靠扶手。", ORANGE, WARM),
    ("03", "恢复", "5-8 分钟", "0%-3%", "2.8-3.5 km/h", "慢走到呼吸明显平稳，心率逐步下降。", BLUE, SKY),
]
col_w = 386
for i, (num, name, time, slope, speed, note, color, tint) in enumerate(stages):
    x = 116 + i * 414
    card(x, stage_y, col_w, 315, tint, 26, LINE)
    round_rect((x + 22, stage_y + 24, x + 84, stage_y + 86), 18, color)
    d.text((x + 36, stage_y + 35), num, font=f_h3, fill="#FFFFFF")
    d.text((x + 104, stage_y + 28), name, font=f_h2, fill=color)
    d.text((x + 26, stage_y + 104), time, font=f_body_bold, fill=INK)
    d.text((x + 26, stage_y + 148), f"坡度 {slope}", font=f_mid, fill=INK)
    d.text((x + 26, stage_y + 184), f"速度 {speed}", font=f_mid, fill=INK)
    draw_wrapped(note, x + 26, stage_y + 224, col_w - 52, f_small, MUTED, 6)

# Heart rate card
card(76, 1325, 1288, 540, CARD, 34, LINE)
round_rect((76, 1325, 1364, 1425), 34, SKY)
d.rectangle((76, 1375, 1364, 1425), fill=SKY)
d.text((116, 1353), "目标心率计算", font=f_title, fill=BLUE)
d.text((500, 1364), "公式为主，个人数据只作为示例", font=f_mid, fill=MUTED)

formula_x, example_x = 116, 760
y = 1460
d.text((formula_x, y), "1. 估算最大心率", font=f_body_bold, fill=BLUE)
y += 46
d.text((formula_x, y), "HRmax = 208 - 0.7 x 年龄", font=f_formula, fill=INK)
y += 54
d.text((formula_x, y), "2. 计算心率储备", font=f_body_bold, fill=BLUE)
y += 46
d.text((formula_x, y), "HRR = HRmax - 静息心率 RHR", font=f_formula, fill=INK)
y += 54
d.text((formula_x, y), "3. Karvonen 目标心率", font=f_body_bold, fill=BLUE)
y += 46
d.text((formula_x, y), "目标心率 = HRR x 强度% + RHR", font=f_formula, fill=INK)
y += 58
round_rect((formula_x, y, formula_x + 568, y + 84), 22, "#F7FAFD", "#C8D8EA", 2)
d.text((formula_x + 24, y + 22), "主训练常用：60%-70%；偏高段：70%-80%", font=f_mid, fill=BLUE)

round_rect((example_x, 1460, 1318, 1818), 28, "#F7FAFD", "#C8D8EA", 2)
d.text((example_x + 28, 1492), "你的示例", font=f_h3, fill=BLUE)
d.text((example_x + 28, 1540), "年龄 20｜静息心率约 90", font=f_mid, fill=INK)
d.text((example_x + 28, 1582), "HRmax = 208 - 0.7 x 20 = 194", font=f_small, fill=BLUE)
d.text((example_x + 28, 1618), "HRR = 194 - 90 = 104", font=f_small, fill=BLUE)
example_rows = [
    ("60%", "152 bpm", "常规主训练下沿"),
    ("70%", "163 bpm", "常规主训练上沿"),
    ("80%", "173 bpm", "偏高段上沿"),
]
row_y = 1668
for pct, bpm, note in example_rows:
    d.text((example_x + 28, row_y), pct, font=f_body_bold, fill=BLUE)
    d.text((example_x + 112, row_y - 8), bpm, font=f_h2, fill=INK)
    d.text((example_x + 300, row_y + 4), note, font=f_small, fill=MUTED)
    row_y += 52
round_rect((example_x + 28, row_y + 8, 1290, row_y + 72), 18, "#FFF7F7", "#F1C0BD", 2)
d.text((example_x + 50, row_y + 26), "持续 >175 或体感异常：降坡度 / 停止", font=f_small, fill=RED)

# Technique card
card(76, 1915, 622, 620, CARD, 34, LINE)
round_rect((76, 1915, 698, 2015), 34, MINT)
d.rectangle((76, 1965, 698, 2015), fill=MINT)
d.text((116, 1943), "姿势和执行重点", font=f_title, fill=GREEN)
y2 = 2045
y2 = draw_bullets(
    [
        "眼睛看前方，别长时间低头看手机。",
        "身体整体微前倾，不要弯腰驼背。",
        "步幅略短，脚掌稳定落地，避免一直踮脚。",
        "手臂自然摆动，扶手只做短暂平衡。",
        "如果必须全程抓扶手，先降坡度或速度。",
        "小腿、跟腱、足底紧张时，不要继续加坡度。",
    ],
    116,
    y2,
    520,
    GREEN,
    f_body,
    14,
)
round_rect((116, y2 + 6, 658, y2 + 86), 22, "#F4FBF7", "#BFE0D0", 2)
d.text((140, y2 + 28), "优先级", font=f_body_bold, fill=GREEN)
d.text((254, y2 + 30), "姿势 > 呼吸 > 心率 > 热量", font=f_small, fill=INK)

# Adjustment row
card(742, 1915, 622, 620, CARD, 34, LINE)
round_rect((742, 1915, 1364, 2015), 34, WARM)
d.rectangle((742, 1965, 1364, 2015), fill=WARM)
section_title("怎么调强度", 782, 1943, ORANGE)
adj = [
    ("太轻松", "时间 → 速度 → 坡度。", GREEN, MINT),
    ("太吃力", "坡度 → 速度 → 间歇。", ORANGE, WARM),
    ("出现疼痛", "停止或降强度。", RED, PINK),
]
adj_y = 2050
for head, body, color, tint in adj:
    card(782, adj_y, 522, 92, tint, 24, LINE)
    d.text((806, adj_y + 24), head, font=f_h3, fill=color)
    d.text((982, adj_y + 28), body, font=f_mid, fill=INK)
    adj_y += 112
round_rect((782, adj_y + 8, 1304, adj_y + 98), 22, "#FFF7F7", "#F1C0BD", 2)
d.text((806, adj_y + 30), "胸闷、头晕、异常心悸：立即停", font=f_mid, fill=RED)

# Bottom weekly & sources
card(76, 2605, 1288, 178, "#FFFFFF", 32, LINE)
d.text((116, 2635), "每周建议", font=f_h2, fill=ORANGE)
d.text((116, 2693), "爬坡 2-4 次｜力量训练 2 次｜每周看平均体重和腰围，不看单日波动", font=f_body, fill=INK)
d.text((116, 2741), "12-3-30 公开版本：12% 坡度、3 mph、30 分钟；3 mph 约 4.8 km/h。", font=f_small, fill=MUTED)

d.text((76, 2870), "资料来源：CDC / AHA / Mayo Clinic / ACSM / ACE 12-3-30 / Cleveland Clinic / Adult Compendium", font=f_micro, fill=MUTED)
d.text((76, 2902), "详情见：健身入门项目 / 05_资料库 / 爬坡训练资料.md", font=f_micro, fill=MUTED)
round_rect((76, 2946, 1364, 3000), 22, NAVY)
d.text((112, 2962), "胸闷、头晕、异常心悸或持续疼痛时，立即降强度或停止；有基础病或旧伤先咨询专业人士。", font=f_small, fill="#FFFFFF")

img.save(OUT_PATH, "PNG", optimize=True)
print(OUT_PATH)
print(OUT_PATH.stat().st_size)
