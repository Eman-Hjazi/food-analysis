"""Build the Arabic executive presentation from notebook results and figures."""

import json
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
RESULTS = json.loads((ROOT / "reports" / "results.json").read_text(encoding="utf-8"))
FIGURES = ROOT / "reports" / "figures"
OUTPUT = ROOT / "reports" / "presentation.pptx"

NAVY = RGBColor(24, 49, 79)
TEAL = RGBColor(15, 118, 110)
ORANGE = RGBColor(234, 123, 44)
WHITE = RGBColor(255, 255, 255)
PALE = RGBColor(240, 246, 248)
INK = RGBColor(39, 52, 65)
MUTED = RGBColor(96, 112, 128)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]


def rtl(paragraph):
    """Set right-to-left text direction for PowerPoint Arabic rendering."""
    paragraph.alignment = PP_ALIGN.RIGHT
    paragraph._p.get_or_add_pPr().set("rtl", "1")


def add_background(slide, color=WHITE):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    slide.shapes._spTree.remove(shape._element)
    slide.shapes._spTree.insert(2, shape._element)


def add_text(slide, text, x, y, w, h, size=20, color=INK, bold=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(0.08)
    frame.margin_right = Inches(0.08)
    frame.margin_top = Inches(0.04)
    frame.margin_bottom = Inches(0.04)
    for index, line in enumerate(text.split("\n")):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        rtl(paragraph)
        paragraph.space_after = Pt(10)
        run = paragraph.add_run()
        run.text = line
        run.font.name = "Arial"
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
    return box


def add_header(slide, title, page):
    add_text(slide, title, 0.65, 0.35, 12.0, 0.65, 26, NAVY, True)
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(1.12), Inches(12.0), Inches(0.05)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = TEAL
    bar.line.fill.background()
    add_text(
        slide,
        f"تحليل الطلب | {page}",
        0.65,
        7.08,
        12.0,
        0.25,
        10,
        MUTED,
    )


def add_card(slide, title, body, x, y, w, h, accent=TEAL):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x),
        Inches(y),
        Inches(w),
        Inches(h),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = PALE
    shape.line.color.rgb = PALE
    add_text(slide, title, x + 0.18, y + 0.15, w - 0.36, 0.4, 17, accent, True)
    add_text(slide, body, x + 0.18, y + 0.65, w - 0.36, h - 0.78, 15, INK)


def add_figure(slide, filename, x, y, w, h):
    path = FIGURES / filename
    if not path.is_file():
        raise FileNotFoundError(f"Required chart not found: {path}")
    slide.shapes.add_picture(str(path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))


def percent(value, digits=0):
    return f"{value:.{digits}%}"


total_orders = RESULTS["orders_total"]
rows = RESULTS["rows"]
weeks = RESULTS["n_weeks"]
centers = RESULTS["n_centers"]
meals = RESULTS["n_meals"]
paired_any = next(item for item in RESULTS["paired"].values() if item["pairs"] == 3110)
promo_lift = paired_any["lift"]
promo_lo = paired_any["ci_lo"]
promo_hi = paired_any["ci_hi"]
promo_share = RESULTS["kpi"]["نسبة الصفوف التي فيها أي عرض"]
promo_order_share = RESULTS["kpi"]["نسبة الطلبات التي جاءت مع عرض"]
buffer_share = RESULTS["buffer_total_top5"] / RESULTS["buffer_total_all"]

# Cover
slide = prs.slides.add_slide(blank)
add_background(slide, NAVY)
add_text(slide, "تحليل الطلب لشركة توصيل وجبات", 0.9, 1.0, 11.6, 1.1, 34, WHITE, True)
add_text(
    slide,
    "من بيانات أسبوعية إلى قرارات أفضل للعروض والمخزون",
    0.9,
    2.25,
    11.6,
    0.65,
    22,
    WHITE,
)
add_card(
    slide,
    "أهم ما تكشفه البيانات",
    f"الطلب مع العروض أعلى بنحو {percent(promo_lift)} عند مقارنة الوجبة نفسها في المركز نفسه.\n"
    f"أعلى 5 وجبات تمثل {percent(buffer_share)} من الاحتياطي الإضافي المقترح.",
    1.0,
    4.0,
    11.3,
    1.9,
    ORANGE,
)
add_text(slide, "ملخص تنفيذي | المصدر: نتائج الدفتر التحليلي", 0.9, 6.8, 11.6, 0.35, 12, WHITE)

# Data and quality
slide = prs.slides.add_slide(blank)
add_background(slide)
add_header(slide, "البيانات جيدة للاتجاهات، مع حدود يجب الانتباه لها", 2)
add_card(slide, "حجم البيانات", f"{rows:,} سجلًا\n{weeks} أسبوعًا\n{centers} مركزًا و{meals} وجبة", 7.0, 1.5, 5.4, 2.0)
add_card(
    slide,
    "فحوص الجودة",
    f"إجمالي الطلبات: {total_orders:,}\n"
    f"قيم مفقودة ومكررة: {RESULTS['miss']:,} و{RESULTS['dup_full']:,}\n"
    "الربط حافظ على عدد الصفوف ومجموع الطلبات.",
    0.8,
    1.5,
    5.7,
    2.0,
    ORANGE,
)
add_card(
    slide,
    "قرار التعامل مع النواقص",
    f"لم نملأ {RESULTS['gap_rows']:,} أسبوعًا مفقودًا بأصفار؛ غياب السجل لا يثبت أن الطلب كان صفرًا.",
    0.8,
    4.0,
    11.6,
    1.6,
)

# Promotion finding
slide = prs.slides.add_slide(blank)
add_background(slide)
add_header(slide, "العروض ترتبط بزيادة الطلب للوجبة نفسها في المركز نفسه", 3)
add_figure(slide, "07_promo_lift_by_type.png", 0.7, 1.4, 7.2, 4.9)
add_card(
    slide,
    f"زيادة مرتبطة بالعروض: {percent(promo_lift)}",
    f"المجال المرجّح 95%: {percent(promo_lo)} إلى {percent(promo_hi)}.\n"
    f"العروض ظهرت في {percent(promo_share, 1)} من السجلات وارتبطت بـ{percent(promo_order_share, 1)} من الطلبات.\n"
    "هذه مقارنة رصدية وليست إثباتًا للسببية.",
    8.15,
    2.0,
    4.2,
    3.6,
    ORANGE,
)

# Inventory finding
slide = prs.slides.add_slide(blank)
add_background(slide)
add_header(slide, "الاحتياطي المقترح يتركز في عدد قليل من الوجبات", 4)
add_figure(slide, "10_buffer_top10.png", 0.65, 1.4, 8.0, 4.9)
add_card(
    slide,
    f"أعلى 5 وجبات = {percent(buffer_share)}",
    f"من إجمالي الاحتياطي الإضافي المقترح.\n"
    f"{RESULTS['n80c']} فئات من {RESULTS['n_cat']} تصنع 80% تقريبًا من الطلب، و{RESULTS['n80m']} وجبة من {RESULTS['n_meal']} تصنع 80%.",
    8.9,
    2.0,
    3.7,
    3.2,
    ORANGE,
)

# Recommendations
slide = prs.slides.add_slide(blank)
add_background(slide)
add_header(slide, "ثلاث خطوات لتحويل النتائج إلى قرارات قابلة للقياس", 5)
add_card(
    slide,
    "1 | اختبروا العرض قبل تعميمه",
    f"النتيجة الحالية: زيادة مرتبطة بالعروض {percent(promo_lift)}.\n"
    "القرار: نفّذوا اختبارًا عشوائيًا مع مجموعة ضابطة.\n"
    "مؤشر النجاح: فرق الطلب والهامش بين المجموعتين.",
    0.8,
    1.5,
    11.6,
    1.35,
    ORANGE,
)
add_card(
    slide,
    "2 | ركّزوا المخزون الاحتياطي",
    f"الدليل: أعلى 5 وجبات تحتاج {percent(buffer_share)} من الاحتياطي المقترح.\n"
    "القرار: ابدأوا بمراجعة هذه الوجبات وفق طلب P90.\n"
    "مؤشر النجاح: انخفاض نفاد الوجبات والهدر.",
    0.8,
    3.05,
    11.6,
    1.35,
)
add_card(
    slide,
    "3 | استخدموا التنبؤ كمساند للشراء",
    f"الدليل: معامل تذبذب الإجمالي الأسبوعي {percent(RESULTS['w_cv'])}.\n"
    "القرار: راجعوا توقعات الطلب مع جدول العروض قبل الشراء.\n"
    "مؤشر النجاح: انخفاض MAE مقارنة بخط الأساس.",
    0.8,
    4.6,
    11.6,
    1.35,
)

# Limits and AI use
slide = prs.slides.add_slide(blank)
add_background(slide)
add_header(slide, "الحدود والاستخدام المسؤول للنتائج", 6)
add_card(
    slide,
    "ما لا تثبته البيانات",
    "العروض لم تُوزع عشوائيًا؛ الارتباط لا يثبت السببية.\n"
    "لا تتوفر بيانات الهامش أو الهدر أو نفاد الوجبات.\n"
    "المدن مشفّرة، وهناك أسابيع مفقودة، ونافذة التنبؤ محدودة.",
    6.9,
    1.5,
    5.5,
    3.0,
    ORANGE,
)
add_card(
    slide,
    "استخدام الذكاء الاصطناعي",
    "استُخدم Claude للمساعدة في كود التحليل والرسوم وصياغة النتائج.\n"
    "الدفتر يعيد إنتاج الأرقام ويفحص حفظ الصفوف ومجموع الطلبات عند الربط.\n"
    "يجب مراجعة النتائج وقياس الهدر والهامش قبل قرارات التشغيل.",
    0.8,
    1.5,
    5.7,
    3.0,
)
add_text(
    slide,
    "المصدر: notebooks/analysis.ipynb وreports/results.json. النتائج ارتباطية وتحتاج إلى اختبار ميداني قبل التعميم.",
    1.0,
    5.2,
    11.3,
    0.8,
    16,
    NAVY,
    True,
)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUTPUT)
print(f"Saved {OUTPUT}")
