
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

# --------------------------------------------------
# Project paths
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
SLIDES_DIR = PROJECT_DIR / "slides"
REPORTS_DIR = PROJECT_DIR / "reporting_data" / "reports"
RESULTS_DIR = PROJECT_DIR / "results"

OUTPUT_FILE = SLIDES_DIR / "MLOps_Assignment_Presentation.pptx"

SLIDES_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# Create the presentation
# --------------------------------------------------

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# --------------------------------------------------
# Theme colors
# --------------------------------------------------

NAVY = RGBColor(24, 42, 65)
TEAL = RGBColor(0, 132, 142)
DARK = RGBColor(45, 52, 60)
LIGHT = RGBColor(245, 248, 250)
WHITE = RGBColor(255, 255, 255)


# --------------------------------------------------
# Slide 1: Code Quality and Linter Results
# --------------------------------------------------

slide = prs.slides.add_slide(prs.slide_layouts[6])

# Slide title
title_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(0.5), Inches(11.8), Inches(0.7)
)
title_p = title_box.text_frame.paragraphs[0]
title_p.text = "Code Quality: Ruff Linter Results"
title_p.font.size = Pt(30)
title_p.font.bold = True
title_p.font.color.rgb = NAVY

# Subtitle
subtitle_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(1.3), Inches(11.8), Inches(0.5)
)
subtitle_p = subtitle_box.text_frame.paragraphs[0]
subtitle_p.text = "Static code analysis of the Part A notebooks"
subtitle_p.font.size = Pt(17)
subtitle_p.font.color.rgb = DARK

# Linter command and output


# Summary
summary_box = slide.shapes.add_textbox(
    Inches(1.0), Inches(5.2), Inches(11.3), Inches(1.0)
)
summary_p = summary_box.text_frame.paragraphs[0]
summary_p.text = (
    "Seven initial import-order warnings were corrected. "
    "The final linting run reported no remaining issues."
)
summary_p.font.size = Pt(17)
summary_p.font.color.rgb = DARK


# Add actual Ruff terminal output to Slide 1
lint_image = SLIDES_DIR / "lint_results.png"

if lint_image.exists():
    slide.shapes.add_picture(
        str(lint_image),
        Inches(1.0),
        Inches(2.0),
        width=Inches(11.3),
    )
else:
    print("Warning: lint_results.png was not found.")


# --------------------------------------------------
# Slide 2: Differential Privacy Comparison
# --------------------------------------------------

slide = prs.slides.add_slide(prs.slide_layouts[6])

# Title
title_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(0.5), Inches(11.8), Inches(0.7)
)
p = title_box.text_frame.paragraphs[0]
p.text = "Differential Privacy: Model Comparison"
p.font.size = Pt(30)
p.font.bold = True
p.font.color.rgb = NAVY

# Subtitle
subtitle_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(1.3), Inches(11.8), Inches(0.5)
)
p = subtitle_box.text_frame.paragraphs[0]
p.text = "Neural network performance on the cleaned athletes dataset (v2)"
p.font.size = Pt(17)
p.font.color.rgb = DARK

# Comparison table
table_data = [
    ["Metric", "Non-DP Model", "DP Model"],
    ["MAE", "111.27", "113.03"],
    ["RMSE", "144.72", "147.62"],
    ["R²", "0.7307", "0.7198"],
]

table_shape = slide.shapes.add_table(
    4, 3, Inches(1.0), Inches(2.0),
    Inches(11.3), Inches(2.4)
)
table = table_shape.table

for row_idx, row_data in enumerate(table_data):
    for col_idx, value in enumerate(row_data):
        cell = table.cell(row_idx, col_idx)
        cell.text = value

        if row_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY

        for paragraph in cell.text_frame.paragraphs:
            paragraph.font.size = Pt(18)
            paragraph.font.bold = row_idx == 0
            paragraph.font.color.rgb = (
                WHITE if row_idx == 0 else DARK
            )

# Privacy budget
privacy_box = slide.shapes.add_textbox(
    Inches(1.0), Inches(4.8), Inches(11.3), Inches(0.7)
)
p = privacy_box.text_frame.paragraphs[0]
p.text = (
    "DP-SGD: ε = 15.93 | δ = 1/24,012 | "
    "noise multiplier = 1.1"
)
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = TEAL

# Interpretation
insight_box = slide.shapes.add_textbox(
    Inches(1.0), Inches(5.7), Inches(11.3), Inches(1.0)
)
p = insight_box.text_frame.paragraphs[0]
p.text = (
    "DP introduced a modest accuracy trade-off: "
    "MAE increased by 1.76 and R² decreased by approximately 0.011."
)
p.font.size = Pt(17)
p.font.color.rgb = DARK


# --------------------------------------------------
# Slide 3: DVC vs. Git LFS
# --------------------------------------------------

slide = prs.slides.add_slide(prs.slide_layouts[6])

# Title
title_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(0.45), Inches(11.8), Inches(0.7)
)
p = title_box.text_frame.paragraphs[0]
p.text = "Data Versioning: DVC vs. Git LFS"
p.font.size = Pt(30)
p.font.bold = True
p.font.color.rgb = NAVY

# Subtitle
subtitle_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(1.2), Inches(11.8), Inches(0.5)
)
p = subtitle_box.text_frame.paragraphs[0]
p.text = "Comparison based on versioning athletes dataset v1 and v2"
p.font.size = Pt(17)
p.font.color.rgb = DARK

# Comparison table
comparison_data = [
    [
        "Criterion",
        "DVC",
        "Git LFS",
    ],
    [
        "Installation",
        "Python package + DVC initialization",
        "Git LFS installation + tracking setup",
    ],
    [
        "Versioning",
        "Tracks data through .dvc pointer files",
        "Tracks large files through Git pointers",
    ],
    [
        "Switching versions",
        "Git restore + dvc checkout",
        "Git checkout/restore tracked versions",
    ],
    [
        "Data storage",
        "Separate DVC cache and remote",
        "Git LFS storage linked to repository",
    ],
]

table_shape = slide.shapes.add_table(
    len(comparison_data),
    3,
    Inches(0.6),
    Inches(1.9),
    Inches(12.1),
    Inches(3.3),
)
table = table_shape.table

table.columns[0].width = Inches(2.3)
table.columns[1].width = Inches(4.9)
table.columns[2].width = Inches(4.9)

for row_idx, row_data in enumerate(comparison_data):
    for col_idx, value in enumerate(row_data):
        cell = table.cell(row_idx, col_idx)
        cell.text = value

        if row_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY

        for paragraph in cell.text_frame.paragraphs:
            paragraph.font.size = Pt(14)
            paragraph.font.bold = row_idx == 0
            paragraph.font.color.rgb = (
                WHITE if row_idx == 0 else DARK
            )

# DP observation
dp_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(5.55), Inches(11.8), Inches(0.65)
)
p = dp_box.text_frame.paragraphs[0]
p.text = (
    "DP effect: MAE 111.27 → 113.03; "
    "R² 0.7307 → 0.7198 (same v2 dataset)."
)
p.font.size = Pt(17)
p.font.color.rgb = TEAL

# Conclusion
conclusion_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(6.25), Inches(11.8), Inches(0.75)
)
p = conclusion_box.text_frame.paragraphs[0]
p.text = (
    "Takeaway: Git LFS was simpler for Git-based workflows; "
    "DVC offered more explicit dataset versioning and storage control. "
    "Neither tool changes DP accuracy."
)
p.font.size = Pt(15)
p.font.color.rgb = DARK


# --------------------------------------------------
# Slide 4: Retail Reporting Insights
# --------------------------------------------------

slide = prs.slides.add_slide(prs.slide_layouts[6])

# Title
title_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(0.45), Inches(11.8), Inches(0.7)
)
p = title_box.text_frame.paragraphs[0]
p.text = "Retail Sales: Reporting Insights"
p.font.size = Pt(30)
p.font.bold = True
p.font.color.rgb = NAVY

# Subtitle
subtitle_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(1.2), Inches(11.8), Inches(0.5)
)
p = subtitle_box.text_frame.paragraphs[0]
p.text = "UCI Online Retail | December 2010 – December 2011"
p.font.size = Pt(17)
p.font.color.rgb = DARK

# Monthly revenue chart
chart_path = REPORTS_DIR / "monthly_revenue.png"

if chart_path.exists():
    slide.shapes.add_picture(
        str(chart_path),
        Inches(0.65),
        Inches(1.9),
        width=Inches(7.4),
    )
else:
    print("Warning: monthly_revenue.png was not found.")

# Key findings
insights_box = slide.shapes.add_textbox(
    Inches(8.3), Inches(1.9), Inches(4.3), Inches(4.6)
)
tf = insights_box.text_frame
tf.word_wrap = True

insights = [
    "Key Findings",
    "",
    "524,878 cleaned positive-sales records",
    "",
    "£10.64M total positive-sales revenue",
    "",
    "November 2011 peaked at £1.50M",
    "",
    "United Kingdom contributed 84.59% of revenue",
    "",
    "Regency Cakestand 3 Tier led merchandise revenue (£174K)",
]

for idx, line in enumerate(insights):
    p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
    p.text = line
    p.font.size = Pt(18 if idx == 0 else 15)
    p.font.bold = idx == 0
    p.font.color.rgb = TEAL if idx == 0 else DARK
    p.space_after = Pt(4)

# Caveat
note_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(6.75), Inches(11.8), Inches(0.35)
)
p = note_box.text_frame.paragraphs[0]
p.text = (
    "Revenue excludes cancelled/nonpositive transactions; "
    "December 2011 is a partial month."
)
p.font.size = Pt(12)
p.font.color.rgb = DARK


# --------------------------------------------------
# Slide 5: Data Lineage
# --------------------------------------------------

slide = prs.slides.add_slide(prs.slide_layouts[6])

# Title
title_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(0.45), Inches(11.8), Inches(0.7)
)
p = title_box.text_frame.paragraphs[0]
p.text = "Retail Reporting: Data Lineage"
p.font.size = Pt(30)
p.font.bold = True
p.font.color.rgb = NAVY

# Subtitle
subtitle_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(1.2), Inches(11.8), Inches(0.5)
)
p = subtitle_box.text_frame.paragraphs[0]
p.text = "Open-source lineage visualization using dbt Core + DuckDB"
p.font.size = Pt(17)
p.font.color.rgb = DARK

# Actual dbt lineage screenshot
lineage_path = SLIDES_DIR / "retail_lineage_graph.png"

if lineage_path.exists():    
        slide.shapes.add_picture(
        str(lineage_path),
        Inches(1.0),
        Inches(1.9),
        width=Inches(11.3),
)

else:
    print("Warning: retail_lineage_graph.png was not found.")

# Explanation
explanation_box = slide.shapes.add_textbox(
    Inches(0.9), Inches(6.3), Inches(11.6), Inches(0.7)
)
p = explanation_box.text_frame.paragraphs[0]
p.text = (
    "Cleaned retail transactions feed a staging model, which "
    "produces monthly, product, and country-level reporting tables."
)
p.font.size = Pt(16)
p.font.color.rgb = DARK


# --------------------------------------------------
# Save the presentation
# --------------------------------------------------

prs.save(OUTPUT_FILE)

print("Presentation created successfully!")
print("Saved to:", OUTPUT_FILE)
print("Number of slides:", len(prs.slides))
