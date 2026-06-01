# 🤖 Robotization Maturity Tool

A web-based self-assessment tool that helps manufacturing organisations evaluate their **robotization maturity level** across seven key dimensions of digital transformation — based on the academic method presented in:

> Hetmanczyk, M. (2024). *A Method to Evaluate the Maturity Level of Robotization of Production Processes in the Context of Digital Transformation.*

Live demo: *(deploy to Streamlit Community Cloud — see below)*  
GitHub: [github.com/cvnkynr/robotization-maturity-tool](https://github.com/cvnkynr/robotization-maturity-tool)

---

## What It Does

1. **Company Info** — Collects name, industry sector, and employee count.
2. **21-Question Assessment** — Presents three questions per key factor (KF1–KF7), each answered on a 1–5 scale with full descriptive option labels.
3. **Maturity Calculation** — Computes per-KF average scores and an overall weighted score, then maps to one of five maturity levels (ML1–ML5).
4. **Visual Results** — Displays a radar chart (spider diagram) and a horizontal bar chart colour-coded by maturity level.
5. **Recommendations** — Provides a prioritised, practical action list to advance to the next maturity level.
6. **PDF Report** — Generates and downloads a styled A4 PDF report containing all results, charts, and recommendations.

---

## Maturity Model

| Level | Label | Score Range | Description |
|-------|-------|-------------|-------------|
| ML1 | Initial | 1.00 – 1.79 | Predominantly manual; no systematic approach to robotization |
| ML2 | Basic | 1.80 – 2.59 | Isolated automation introduced; lacks integration |
| ML3 | Defined | 2.60 – 3.39 | Significant robotization with partial digital integration |
| ML4 | Advanced | 3.40 – 4.19 | Highly robotized and data-driven with strategic alignment |
| ML5 | Optimised | 4.20 – 5.00 | World-class, autonomous, self-optimising production |

### Key Factors (KF)

| # | Key Factor | What It Measures |
|---|-----------|-----------------|
| KF1 | Technical Infrastructure & Equipment | Physical automation assets, robots, maintenance, connectivity |
| KF2 | Automation & Robotization Level | Breadth and flexibility of robot deployment |
| KF3 | Digital Integration & Connectivity | MES/ERP/IIoT integration, digital twins |
| KF4 | Human Resources & Competencies | Workforce skills, training, management commitment |
| KF5 | Process Management & Standardisation | Documentation, quality inspection, continuous improvement |
| KF6 | Data Management & Analytics | Data collection, analytics maturity, data governance |
| KF7 | Strategy, Innovation & External Collaboration | Roadmap, R&D investment, ecosystem partnerships |

---

## Project Structure

```
robotization-maturity-tool/
├── app.py            # Streamlit UI — intro, questions, and results pages
├── questions.py      # All KF data, question bank, ML definitions, recommendations
├── logic.py          # Score calculation, maturity level mapping, summary builder
├── charts.py         # Radar chart + bar chart (matplotlib, dark theme)
├── pdf_export.py     # ReportLab PDF generation
├── requirements.txt
└── README.md
```

---

## How to Run Locally

### Prerequisites
- Python 3.10 or higher
- pip

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/cvnkynr/robotization-maturity-tool.git
cd robotization-maturity-tool

# 2. (Optional but recommended) Create a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

The app will open automatically at **http://localhost:8501**.

---

## Deploy to Streamlit Community Cloud (Free)

1. Push this repo to GitHub under `cvnkynr/robotization-maturity-tool`.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app** → select the repo → set `app.py` as the main file.
4. Click **Deploy** — your public URL will be live in ~2 minutes.

---

## How It Works (Technical)

### Score Calculation (`logic.py`)
- Each question is answered on a **1–5 integer scale**.
- A **KF score** is the unweighted average of its three question scores.
- The **overall score** is the unweighted average of the seven KF scores.
- The overall score is mapped to a maturity level using fixed thresholds defined in `questions.py`.

### Questions (`questions.py`)
- All question text, answer options, and score mappings live here.
- `MATURITY_LEVELS` defines level labels, score ranges, colours, and descriptions.
- `RECOMMENDATIONS` maps each level to a current-state summary and five actionable next steps.

### Charts (`charts.py`)
- Uses **matplotlib** with a dark theme consistent with the UI.
- `radar_chart()` — polar subplot with closed polygon fill and score annotations.
- `bar_chart()` — horizontal bars colour-coded by the maturity level of each KF score.
- `fig_to_bytes()` — converts any figure to PNG bytes (used by both Streamlit and the PDF exporter).

### PDF Export (`pdf_export.py`)
- Built with **ReportLab Platypus** (flow-based layout on A4).
- Includes: cover/header, company info table, overall score badge, dual chart layout, KF scores table, and recommendations.
- Charts are rendered at 150 dpi and embedded as inline images.

---

## Customisation

| What to change | Where |
|----------------|-------|
| Questions or answer options | `questions.py` → `KEY_FACTORS` |
| Maturity level thresholds | `questions.py` → `MATURITY_LEVELS` |
| Recommendations text | `questions.py` → `RECOMMENDATIONS` |
| Chart colours / style | `charts.py` |
| PDF layout / fonts | `pdf_export.py` |
| UI colours / CSS | `app.py` (Custom CSS block) |

---

## References

Hetmanczyk, M. (2024). *A Method to Evaluate the Maturity Level of Robotization of Production Processes in the Context of Digital Transformation.* [DOI / journal details as available]

---

## License

MIT License — free to use, modify, and distribute.
