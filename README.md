# Habit Analytics

A Python-powered data analytics project that transforms a simple habit tracker concept into a professional data analysis pipeline. This project demonstrates end-to-end analytics skills: **data generation**, **Excel automation**, **statistical analysis**, and **data visualization**.

> **Before:** An Excel template with checkboxes.
> **After:** A full analytics pipeline with insights, streak analysis, correlations, and publication-ready charts.

---

## Project Structure

```
habit-analytics/
├── habit_analytics/
│   ├── __init__.py
│   ├── generator.py      # Programmatic Excel tracker creation (openpyxl)
│   ├── analyzer.py       # Statistical analysis engine (pandas)
│   ├── visualizer.py     # Data visualization suite (matplotlib / seaborn)
│   └── sample_data.py    # Realistic synthetic data generator
├── main.py               # Demo pipeline entry point
├── README.md             # This file
├── data/                 # Generated Excel files
└── output/               # Generated charts & reports
```

---

## What This Project Demonstrates

| Skill | Evidence |
|---|---|
| **Python Programming** | Object-oriented modules, clean API design |
| **Excel Automation** | Creates formatted `.xlsx` with openpyxl (formulas, colors, sparklines) |
| **Data Manipulation** | Pandas aggregation, pivot tables, time-series analysis |
| **Statistical Analysis** | Completion rates, streak detection, correlation matrices, day-of-week patterns |
| **Data Visualization** | Seaborn / matplotlib heatmaps, bar charts, line plots, correlation matrices |
| **Pipeline Design** | End-to-end workflow from raw data → insights → charts |

---

## Quick Start

### 1. Clone & Setup

```bash
# Install dependencies
pip install pandas openpyxl matplotlib seaborn
```

### 2. Run the Demo Pipeline

```bash
python main.py
```

This single command:
1. **Generates** a formatted Excel habit tracker with sample data
2. **Analyzes** the data for patterns, streaks, and correlations
3. **Visualizes** the findings in publication-ready charts

### 3. Check the Outputs

- `data/habit_tracker_sample.xlsx` — The generated Excel tracker
- `output/` — PNG charts and a text summary report

---

## What the Analysis Reveals

The `analyzer.py` module computes:

- **Overall Completion Rate**: Percentage of habits completed across the month
- **Per-Habit Stats**: Which habits are strongest/weakest
- **Streak Analysis**: Longest consecutive streak per habit, plus current streak
- **Day-of-Week Patterns**: Are weekends worse? Is Monday the strongest day?
- **Weekly Trends**: Completion improving or declining over the month?
- **Habit Correlations**: Which habits cluster together? (e.g., Exercise ↔ Sleep quality)
- **Momentum Score**: A composite metric for overall discipline

---

## Sample Output

### Text Summary Report

```
📊 HABIT ANALYTICS REPORT
═══════════════════════════════════════

Dataset Overview:
  Habits Tracked: 10
  Days Analyzed: 31
  Total Possible Completions: 310
  Actual Completions: 187
  Overall Completion Rate: 60.3%

Top Performers:
  1. Read 30 mins        — 80.6% (25/31 days)
  2. Exercise            — 74.2% (23/31 days)
  3. Meditate            — 71.0% (22/31 days)

Needs Improvement:
  1. No Sugar            — 38.7% (12/31 days)
  2. Wake up 6 AM        — 45.2% (14/31 days)
  3. Cold Shower         — 48.4% (15/31 days)

Streak Analysis:
  Longest Streak: 8 days (Read 30 mins)
  Average Streak: 3.2 days
  Current Streaks: [4, 2, 0, 1, ...]

Day-of-Week Patterns:
  Best Day:  Tuesday (68.2%)
  Worst Day: Saturday (51.6%)

Weekly Trends:
  Week 1: 62.9% → Week 2: 58.1% → Week 3: 61.3% → Week 4: 59.7%

Habit Correlations (Top 3):
  • Exercise + Sleep 8 hrs   : 0.72
  • Read 30 mins + Meditate  : 0.65
  • No Sugar + Wake up 6 AM  : 0.54
```

### Charts Generated

| Chart | Description |
|---|---|
| `completion_heatmap.png` | Calendar-style heatmap of every habit × day |
| `completion_rates.png` | Horizontal bar chart ranking habits by completion % |
| `streak_analysis.png` | Longest vs current streaks per habit |
| `day_of_week.png` | Grouped bar chart showing completion by weekday |
| `weekly_trend.png` | Line plot of weekly completion rates over time |
| `correlation_matrix.png` | Seaborn heatmap showing which habits reinforce each other |
| `momentum_dashboard.png` | Combined 4-panel summary dashboard |

---

## Why This Works for Interviews

When an interviewer asks, *"Tell me about a project you built,"* you can say:

> *"I started with a habit tracker in Excel and realized it wasn't demonstrating analytics. So I rebuilt it as a Python pipeline. I used openpyxl to programmatically generate the formatted Excel file — formulas, color coding, and sparklines — which shows I can automate Excel workflows. Then I used pandas to compute completion rates, detect streaks, analyze day-of-week patterns, and build a correlation matrix. Finally, I used seaborn and matplotlib to create a 7-chart visualization suite. The whole thing is modular, documented, and runs with one command."*

This hits every checkbox a data analytics interviewer wants to hear.

---

## Key Modules

### `generator.py`
- Creates a formatted Excel workbook identical to the original template
- Applies color-coded weeks, COUNTIF formulas, and SPARKLINE progress bars
- Uses `openpyxl` for styling, borders, and conditional formatting

### `analyzer.py`
- `HabitAnalyzer` class wraps a pandas DataFrame
- Methods: `completion_rates()`, `streak_analysis()`, `day_of_week_patterns()`, `weekly_trends()`, `correlation_matrix()`, `generate_report()`
- Returns structured dicts ready for visualization or JSON export

### `visualizer.py`
- `HabitVisualizer` class takes analyzer outputs and renders charts
- Uses `seaborn` for statistical plots and `matplotlib` for layout control
- Saves publication-quality PNGs at 300 DPI

---

## License

MIT — free to use, modify, and share.

---

**Built for data analysts who want to turn a simple idea into a portfolio-worthy project.**
