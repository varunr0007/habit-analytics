"""
Sample Data Generator — Creates realistic synthetic habit data for demonstration.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import calendar


class SampleDataGenerator:
    """Generates realistic habit tracking data with meaningful patterns."""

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

    # Realistic completion probabilities and correlations
    BASE_RATES = {
        "Exercise": 0.75,
        "Read 30 mins": 0.80,
        "Meditate": 0.70,
        "Sleep 8 hrs": 0.65,
        "No Sugar": 0.40,
        "Wake up 6 AM": 0.45,
        "Cold Shower": 0.50,
        "Journal": 0.60,
        "Walk 10k steps": 0.72,
        "Drink 3L water": 0.78,
    }

    # Positive correlations (habits that cluster together)
    CORRELATIONS = [
        ("Exercise", "Sleep 8 hrs", 0.25),
        ("Exercise", "Walk 10k steps", 0.20),
        ("Read 30 mins", "Meditate", 0.22),
        ("Wake up 6 AM", "Cold Shower", 0.18),
        ("No Sugar", "Wake up 6 AM", 0.15),
        ("Drink 3L water", "Exercise", 0.12),
        ("Journal", "Meditate", 0.10),
    ]

    def __init__(self, year: int, month: int, seed: int = 42):
        self.year = year
        self.month = month
        self.num_days = calendar.monthrange(year, month)[1]
        self.rng = np.random.default_rng(seed)

    def generate(self) -> pd.DataFrame:
        """Generate a DataFrame of habit completions with realistic patterns."""
        dates = [datetime(self.year, self.month, d) for d in range(1, self.num_days + 1)]
        data = {"date": dates}

        # Base completion matrix
        completions = {}
        for habit in self.HABITS:
            base = self.BASE_RATES[habit]
            # Add weekday/weekend patterns
            probs = []
            for d in dates:
                if d.weekday() >= 5:  # Weekend
                    probs.append(base * 0.85)  # Slightly harder on weekends
                else:
                    probs.append(base * 1.05)
            completions[habit] = self.rng.random(len(dates)) < np.clip(probs, 0, 1)

        # Apply correlations
        for h1, h2, strength in self.CORRELATIONS:
            for i in range(len(dates)):
                if completions[h1][i] and self.rng.random() < strength:
                    completions[h2][i] = True
                if completions[h2][i] and self.rng.random() < strength:
                    completions[h1][i] = True

        # Convert to DataFrame
        for habit in self.HABITS:
            data[habit] = completions[habit]

        df = pd.DataFrame(data)
        df["weekday"] = df["date"].dt.day_name()
        df["week"] = df["date"].dt.isocalendar().week
        return df

    def to_excel_format(self, df: pd.DataFrame) -> dict:
        """Convert DataFrame to a dict of {habit: [bool, ...]} for Excel injection."""
        return {habit: df[habit].tolist() for habit in self.HABITS}


if __name__ == "__main__":
    gen = SampleDataGenerator(2026, 1)
    df = gen.generate()
    print(df.head())
    print(f"\nShape: {df.shape}")
    print(f"\nCompletion rates:")
    print(df[SampleDataGenerator.HABITS].mean().sort_values(ascending=False))
