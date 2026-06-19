"""
Habit Analytics Pipeline — End-to-end demo.

Run this script to:
  1. Generate a formatted Excel habit tracker
  2. Create realistic synthetic data
  3. Analyze the data for patterns, streaks, and correlations
  4. Generate publication-ready charts
  5. Save a text summary report

Usage:
    python main.py
"""

import os
import sys

# Ensure package is importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from habit_analytics.generator import HabitTrackerGenerator
from habit_analytics.sample_data import SampleDataGenerator
from habit_analytics.analyzer import HabitAnalyzer
from habit_analytics.visualizer import HabitVisualizer


# ─── Configuration ───
YEAR = 2026
MONTH = 1
HABITS = [
    "Exercise",
    "Read 30 mins",
    "Meditate",
    "Sleep 8 hrs",
    "No Sugar",
    "Wake up 6 AM",
    "Cold Shower",
    "Journal",
    "Walk 10k steps",
    "Drink 3L water",
]

DATA_DIR = "data"
OUTPUT_DIR = "output"


def main():
    print("=" * 55)
    print("  HABIT ANALYTICS PIPELINE")
    print("=" * 55)
    print()

    # ─── Step 1: Generate Excel Template ───
    print("[1/5] Generating Excel habit tracker...")
    generator = HabitTrackerGenerator(YEAR, MONTH, HABITS)
    generator.build()
    excel_path = os.path.join(DATA_DIR, f"habit_tracker_{YEAR}_{MONTH:02d}.xlsx")
    generator.save(excel_path)
    print(f"      [OK] Saved: {excel_path}")
    print()

    # ─── Step 2: Generate Sample Data ───
    print("[2/5] Creating realistic synthetic data...")
    data_gen = SampleDataGenerator(YEAR, MONTH, seed=42)
    df = data_gen.generate()
    csv_path = os.path.join(DATA_DIR, f"sample_data_{YEAR}_{MONTH:02d}.csv")
    df.to_csv(csv_path, index=False)
    print(f"      [OK] Saved: {csv_path}")
    print(f"      -> {len(df)} days x {len(HABITS)} habits = {len(df) * len(HABITS)} data points")
    print()

    # ─── Step 3: Analyze ───
    print("[3/5] Running statistical analysis...")
    analyzer = HabitAnalyzer(df)
    overview = analyzer.overview()
    print(f"      -> Overall completion rate: {overview['overall_completion_rate']:.1%}")
    print(f"      -> Average per day: {overview['average_per_day']:.1f} habits")
    print()

    # ─── Step 4: Visualize ───
    print("[4/5] Generating charts...")
    viz = HabitVisualizer(output_dir=OUTPUT_DIR)
    viz.plot_completion_heatmap(df)
    viz.plot_completion_rates(analyzer.completion_rates())
    viz.plot_streak_analysis(analyzer.streak_analysis())
    viz.plot_day_of_week(analyzer.day_of_week_patterns())
    viz.plot_weekly_trend(analyzer.weekly_trends())
    viz.plot_correlation_matrix(analyzer.correlation_matrix())
    viz.plot_dashboard(analyzer)
    print(f"      [OK] 7 charts saved to {OUTPUT_DIR}/")
    print()

    # ─── Step 5: Save Report ───
    print("[5/5] Writing summary report...")
    report = analyzer.generate_report()
    report_path = os.path.join(OUTPUT_DIR, "report.txt")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"      [OK] Saved: {report_path}")
    print()

    # ─── Done ───
    print("=" * 55)
    print("  PIPELINE COMPLETE")
    print("=" * 55)
    print()
    print("Outputs:")
    print(f"  - Excel tracker:  {os.path.abspath(excel_path)}")
    print(f"  - CSV data:       {os.path.abspath(csv_path)}")
    print(f"  - Charts:         {os.path.abspath(OUTPUT_DIR)}/")
    print(f"  - Text report:    {os.path.abspath(report_path)}")
    print()
    print("Preview of report:")
    print("-" * 55)
    print(report[:800] + "..." if len(report) > 800 else report)
    print("-" * 55)


if __name__ == "__main__":
    main()
