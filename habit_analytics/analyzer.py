"""
Habit Analyzer — Statistical analysis engine for habit tracking data.
"""

import pandas as pd
import numpy as np
from datetime import datetime
import calendar


class HabitAnalyzer:
    """Analyzes habit tracking data and extracts actionable insights."""

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.habits = [c for c in df.columns if c not in ["date", "weekday", "week"]]
        self.num_days = len(df)
        self.num_habits = len(self.habits)

    # ─── Overview Metrics ───

    def overview(self) -> dict:
        total_possible = self.num_days * self.num_habits
        total_completed = int(self.df[self.habits].sum().sum())
        return {
            "habits_tracked": self.num_habits,
            "days_analyzed": self.num_days,
            "total_possible": total_possible,
            "total_completed": total_completed,
            "overall_completion_rate": total_completed / total_possible,
            "average_per_day": total_completed / self.num_days,
        }

    # ─── Per-Habit Stats ───

    def completion_rates(self) -> pd.Series:
        return self.df[self.habits].mean().sort_values(ascending=False)

    def top_performers(self, n: int = 3) -> pd.Series:
        return self.completion_rates().head(n)

    def needs_improvement(self, n: int = 3) -> pd.Series:
        return self.completion_rates().tail(n)

    # ─── Streak Analysis ───

    def streak_analysis(self) -> pd.DataFrame:
        records = []
        for habit in self.habits:
            arr = self.df[habit].values.astype(bool)
            longest = self._longest_streak(arr)
            current = self._current_streak(arr)
            records.append({
                "habit": habit,
                "longest_streak": longest,
                "current_streak": current,
            })
        return pd.DataFrame(records).set_index("habit")

    @staticmethod
    def _longest_streak(arr: np.ndarray) -> int:
        max_streak = streak = 0
        for val in arr:
            if val:
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 0
        return max_streak

    @staticmethod
    def _current_streak(arr: np.ndarray) -> int:
        streak = 0
        for val in reversed(arr):
            if val:
                streak += 1
            else:
                break
        return streak

    # ─── Day-of-Week Patterns ───

    def day_of_week_patterns(self) -> pd.Series:
        dow = self.df.groupby("weekday")[self.habits].mean().mean(axis=1)
        order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        return dow.reindex([d for d in order if d in dow.index])

    # ─── Weekly Trends ───

    def weekly_trends(self) -> pd.Series:
        weekly = self.df.groupby("week")[self.habits].mean().mean(axis=1)
        return weekly

    # ─── Correlation Matrix ───

    def correlation_matrix(self) -> pd.DataFrame:
        return self.df[self.habits].corr()

    def top_correlations(self, n: int = 3) -> list:
        corr = self.correlation_matrix()
        pairs = []
        for i in range(len(corr.columns)):
            for j in range(i + 1, len(corr.columns)):
                h1 = corr.columns[i]
                h2 = corr.columns[j]
                pairs.append((h1, h2, corr.iloc[i, j]))
        pairs.sort(key=lambda x: x[2], reverse=True)
        return pairs[:n]

    # ─── Momentum Score ───

    def momentum_score(self) -> float:
        """Composite score: 0-100 based on completion rate, consistency, and streaks."""
        rate = self.overview()["overall_completion_rate"]
        streaks = self.streak_analysis()
        avg_streak = streaks["longest_streak"].mean() / self.num_days
        consistency = 1 - self.df[self.habits].std(axis=1).mean()  # lower variance = higher consistency
        return round((rate * 0.5 + avg_streak * 0.3 + consistency * 0.2) * 100, 1)

    # ─── Report Generation ───

    def generate_report(self) -> str:
        ov = self.overview()
        top = self.top_performers()
        bottom = self.needs_improvement()
        streaks = self.streak_analysis()
        dow = self.day_of_week_patterns()
        weekly = self.weekly_trends()
        top_corr = self.top_correlations()
        momentum = self.momentum_score()

        lines = [
            "HABIT ANALYTICS REPORT",
            "=" * 50,
            "",
            "Dataset Overview:",
            f"  Habits Tracked: {ov['habits_tracked']}",
            f"  Days Analyzed: {ov['days_analyzed']}",
            f"  Total Possible Completions: {ov['total_possible']}",
            f"  Actual Completions: {ov['total_completed']}",
            f"  Overall Completion Rate: {ov['overall_completion_rate']:.1%}",
            "",
            "Top Performers:",
        ]
        for i, (habit, rate) in enumerate(top.items(), 1):
            completed = int(rate * self.num_days)
            lines.append(f"  {i}. {habit:<20} - {rate:.1%} ({completed}/{self.num_days} days)")

        lines.extend(["", "Needs Improvement:"])
        for i, (habit, rate) in enumerate(bottom.items(), 1):
            completed = int(rate * self.num_days)
            lines.append(f"  {i}. {habit:<20} - {rate:.1%} ({completed}/{self.num_days} days)")

        lines.extend(["", "Streak Analysis:"])
        longest_habit = streaks["longest_streak"].idxmax()
        lines.append(f"  Longest Streak: {streaks.loc[longest_habit, 'longest_streak']} days ({longest_habit})")
        lines.append(f"  Average Longest Streak: {streaks['longest_streak'].mean():.1f} days")

        lines.extend(["", "Day-of-Week Patterns:"])
        best_day = dow.idxmax()
        worst_day = dow.idxmin()
        lines.append(f"  Best Day:  {best_day} ({dow[best_day]:.1%})")
        lines.append(f"  Worst Day: {worst_day} ({dow[worst_day]:.1%})")

        lines.extend(["", "Weekly Trends:"])
        for week, rate in weekly.items():
            lines.append(f"  Week {week}: {rate:.1%}")

        lines.extend(["", "Habit Correlations (Top 3):"])
        for h1, h2, corr in top_corr:
            lines.append(f"  * {h1:<20} + {h2:<20} : {corr:.2f}")

        lines.extend(["", f"Momentum Score: {momentum}/100"])
        lines.append("")

        return "\n".join(lines)


if __name__ == "__main__":
    from sample_data import SampleDataGenerator
    gen = SampleDataGenerator(2026, 1)
    df = gen.generate()
    analyzer = HabitAnalyzer(df)
    print(analyzer.generate_report())
