"""
Habit Visualizer — Publication-ready chart generation for habit analytics.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import pandas as pd
import numpy as np
from datetime import datetime
import os

import os


class HabitVisualizer:
    """Generates a suite of charts from HabitAnalyzer outputs."""

    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        self.style = "seaborn-v0_8-whitegrid"

    # ─── Helpers ───

    def _save(self, fig, filename: str):
        path = os.path.join(self.output_dir, filename)
        fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        return filename

    # ─── 1. Completion Heatmap ───

    def plot_completion_heatmap(self, df: pd.DataFrame):
        habits = [c for c in df.columns if c not in ["date", "weekday", "week"]]
        data = df[habits].T.astype(float)
        data.columns = [d.strftime("%d") for d in df["date"]]

        with plt.style.context(self.style):
            fig, ax = plt.subplots(figsize=(14, 6))
            sns.heatmap(
                data,
                cmap="YlGn",
                linewidths=0.5,
                linecolor="white",
                cbar_kws={"label": "Completed"},
                ax=ax,
                vmin=0, vmax=1,
            )
            ax.set_title("Habit Completion Calendar", fontsize=14, fontweight="bold", pad=15)
            ax.set_xlabel("Day of Month", fontsize=11)
            ax.set_ylabel("Habit", fontsize=11)
            plt.tight_layout()
            return self._save(fig, "completion_heatmap.png")

    # ─── 2. Completion Rates Bar Chart ───

    def plot_completion_rates(self, rates: pd.Series):
        with plt.style.context(self.style):
            fig, ax = plt.subplots(figsize=(10, 6))
            colors = plt.cm.RdYlGn(rates.values)
            bars = ax.barh(rates.index, rates.values * 100, color=colors, edgecolor="black", linewidth=0.5)
            ax.set_xlim(0, 100)
            ax.set_xlabel("Completion Rate (%)", fontsize=11)
            ax.set_title("Habit Completion Rates", fontsize=14, fontweight="bold", pad=15)
            ax.invert_yaxis()

            for bar, val in zip(bars, rates.values):
                ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
                        f"{val:.1f}%", va="center", fontsize=9)

            ax.axvline(x=50, color="red", linestyle="--", alpha=0.5, label="50% threshold")
            ax.legend()
            plt.tight_layout()
            return self._save(fig, "completion_rates.png")

    # ─── 3. Streak Analysis ───

    def plot_streak_analysis(self, streak_df: pd.DataFrame):
        with plt.style.context(self.style):
            fig, ax = plt.subplots(figsize=(10, 6))
            x = np.arange(len(streak_df))
            width = 0.35
            bars1 = ax.bar(x - width/2, streak_df["longest_streak"], width, label="Longest Streak", color="#4CAF50")
            bars2 = ax.bar(x + width/2, streak_df["current_streak"], width, label="Current Streak", color="#2196F3")
            ax.set_xticks(x)
            ax.set_xticklabels(streak_df.index, rotation=45, ha="right")
            ax.set_ylabel("Days", fontsize=11)
            ax.set_title("Streak Analysis by Habit", fontsize=14, fontweight="bold", pad=15)
            ax.legend()

            for bar in bars1:
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                        f"{int(bar.get_height())}", ha="center", fontsize=8)
            for bar in bars2:
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                        f"{int(bar.get_height())}", ha="center", fontsize=8)

            plt.tight_layout()
            return self._save(fig, "streak_analysis.png")

    # ─── 4. Day-of-Week Patterns ───

    def plot_day_of_week(self, dow: pd.Series):
        with plt.style.context(self.style):
            fig, ax = plt.subplots(figsize=(9, 5))
            colors = ["#4CAF50" if v == dow.max() else "#F44336" if v == dow.min() else "#607D8B" for v in dow.values]
            bars = ax.bar(dow.index, dow.values * 100, color=colors, edgecolor="black", linewidth=0.5)
            ax.set_ylabel("Completion Rate (%)", fontsize=11)
            ax.set_title("Completion Rate by Day of Week", fontsize=14, fontweight="bold", pad=15)
            ax.set_ylim(0, 100)
            plt.xticks(rotation=30, ha="right")

            for bar, val in zip(bars, dow.values):
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                        f"{val:.1f}%", ha="center", fontsize=9)

            plt.tight_layout()
            return self._save(fig, "day_of_week.png")

    # ─── 5. Weekly Trend ───

    def plot_weekly_trend(self, weekly: pd.Series):
        with plt.style.context(self.style):
            fig, ax = plt.subplots(figsize=(9, 5))
            ax.plot(weekly.index, weekly.values * 100, marker="o", linewidth=2.5, markersize=8, color="#2196F3")
            ax.fill_between(weekly.index, weekly.values * 100, alpha=0.2, color="#2196F3")
            ax.set_xlabel("Week Number", fontsize=11)
            ax.set_ylabel("Completion Rate (%)", fontsize=11)
            ax.set_title("Weekly Completion Trend", fontsize=14, fontweight="bold", pad=15)
            ax.set_ylim(0, 100)
            ax.axhline(y=50, color="red", linestyle="--", alpha=0.5)
            for x, y in zip(weekly.index, weekly.values * 100):
                ax.text(x, y + 2, f"{y:.1f}%", ha="center", fontsize=9)
            plt.tight_layout()
            return self._save(fig, "weekly_trend.png")

    # ─── 6. Correlation Matrix ───

    def plot_correlation_matrix(self, corr: pd.DataFrame):
        with plt.style.context(self.style):
            fig, ax = plt.subplots(figsize=(10, 8))
            mask = np.triu(np.ones_like(corr, dtype=bool))
            sns.heatmap(
                corr,
                mask=mask,
                annot=True,
                fmt=".2f",
                cmap="RdBu_r",
                center=0,
                vmin=-1, vmax=1,
                square=True,
                linewidths=0.5,
                cbar_kws={"label": "Correlation"},
                ax=ax,
            )
            ax.set_title("Habit Correlation Matrix", fontsize=14, fontweight="bold", pad=15)
            plt.tight_layout()
            return self._save(fig, "correlation_matrix.png")

    # ─── 7. Momentum Dashboard ───

    def plot_dashboard(self, analyzer):
        """4-panel summary dashboard."""
        with plt.style.context(self.style):
            fig, axes = plt.subplots(2, 2, figsize=(14, 10))
            fig.suptitle(f"Habit Analytics Dashboard — Momentum: {analyzer.momentum_score()}/100",
                         fontsize=16, fontweight="bold", y=0.98)

            # Top-left: Completion rates
            rates = analyzer.completion_rates()
            colors = plt.cm.RdYlGn(rates.values)
            ax = axes[0, 0]
            ax.barh(rates.index, rates.values * 100, color=colors, edgecolor="black", linewidth=0.5)
            ax.set_xlim(0, 100)
            ax.set_title("Completion Rates", fontsize=12, fontweight="bold")
            ax.invert_yaxis()
            ax.set_xlabel("%")

            # Top-right: Day-of-week
            ax = axes[0, 1]
            dow = analyzer.day_of_week_patterns()
            ax.bar(dow.index, dow.values * 100, color="#607D8B", edgecolor="black", linewidth=0.5)
            ax.set_title("Day-of-Week Pattern", fontsize=12, fontweight="bold")
            ax.set_ylabel("%")
            plt.setp(ax.xaxis.get_majorticklabels(), rotation=30, ha="right")

            # Bottom-left: Weekly trend
            ax = axes[1, 0]
            weekly = analyzer.weekly_trends()
            ax.plot(weekly.index, weekly.values * 100, marker="o", color="#2196F3", linewidth=2)
            ax.fill_between(weekly.index, weekly.values * 100, alpha=0.2, color="#2196F3")
            ax.set_title("Weekly Trend", fontsize=12, fontweight="bold")
            ax.set_ylabel("%")
            ax.set_xlabel("Week")
            ax.set_ylim(0, 100)

            # Bottom-right: Top 5 streaks
            ax = axes[1, 1]
            streaks = analyzer.streak_analysis().sort_values("longest_streak", ascending=True).tail(5)
            ax.barh(streaks.index, streaks["longest_streak"], color="#4CAF50", edgecolor="black", linewidth=0.5)
            ax.set_title("Top 5 Longest Streaks", fontsize=12, fontweight="bold")
            ax.set_xlabel("Days")

            plt.tight_layout(rect=[0, 0, 1, 0.95])
            return self._save(fig, "momentum_dashboard.png")


if __name__ == "__main__":
    from sample_data import SampleDataGenerator
    from analyzer import HabitAnalyzer

    gen = SampleDataGenerator(2026, 1)
    df = gen.generate()
    analyzer = HabitAnalyzer(df)
    viz = HabitVisualizer()

    print("Generating charts...")
    viz.plot_completion_heatmap(df)
    viz.plot_completion_rates(analyzer.completion_rates())
    viz.plot_streak_analysis(analyzer.streak_analysis())
    viz.plot_day_of_week(analyzer.day_of_week_patterns())
    viz.plot_weekly_trend(analyzer.weekly_trends())
    viz.plot_correlation_matrix(analyzer.correlation_matrix())
    viz.plot_dashboard(analyzer)
    print("Done. Check the output/ directory.")
