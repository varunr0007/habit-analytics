"""
Habit Tracker Generator — Programmatically creates a formatted Excel habit tracker.
Replicates the original Excel template using openpyxl, but with clean, reusable code.
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, numbers
from openpyxl.utils import get_column_letter
from datetime import datetime, timedelta
import calendar
import os


class HabitTrackerGenerator:
    """Generates a professional Excel habit tracker with formulas, colors, and sparklines."""

    # Color palette (replicating the original Excel aesthetic)
    COLORS = {
        "week1": "FFF2CC",   # pale yellow
        "week2": "CFE2F3",   # pale blue
        "week3": "F4CCCC",   # pale red
        "week4": "D9EAD3",   # pale green
        "week5": "E5D5F5",   # pale purple
        "header": "38761D",  # dark green
        "header_font": "FFFFFF",
        "accent": "6AA84F",  # medium green
        "border": "B7B7B7",
    }

    def __init__(self, year: int, month: int, habits: list[str]):
        self.year = year
        self.month = month
        self.habits = habits
        self.num_days = calendar.monthrange(year, month)[1]
        self.wb = Workbook()
        self.ws = self.wb.active
        self.ws.title = "Habit Tracker"

    def _fill(self, color: str) -> PatternFill:
        return PatternFill(start_color=color, end_color=color, fill_type="solid")

    def _font(self, color: str, bold: bool = False, size: int = 10) -> Font:
        return Font(color=color, bold=bold, size=size, name="Calibri")

    def _border(self) -> Border:
        thin = Side(style="thin", color=self.COLORS["border"])
        return Border(left=thin, right=thin, top=thin, bottom=thin)

    def _week_color(self, day_index: int) -> str:
        """Return week color for a given day index (0-based)."""
        week_map = {
            0: self.COLORS["week1"], 1: self.COLORS["week1"],
            2: self.COLORS["week1"], 3: self.COLORS["week1"],
            4: self.COLORS["week1"], 5: self.COLORS["week1"], 6: self.COLORS["week1"],
            7: self.COLORS["week2"], 8: self.COLORS["week2"], 9: self.COLORS["week2"],
            10: self.COLORS["week2"], 11: self.COLORS["week2"], 12: self.COLORS["week2"], 13: self.COLORS["week2"],
            14: self.COLORS["week3"], 15: self.COLORS["week3"], 16: self.COLORS["week3"],
            17: self.COLORS["week3"], 18: self.COLORS["week3"], 19: self.COLORS["week3"], 20: self.COLORS["week3"],
            21: self.COLORS["week4"], 22: self.COLORS["week4"], 23: self.COLORS["week4"],
            24: self.COLORS["week4"], 25: self.COLORS["week4"], 26: self.COLORS["week4"], 27: self.COLORS["week4"],
            28: self.COLORS["week5"], 29: self.COLORS["week5"], 30: self.COLORS["week5"],
        }
        return week_map.get(day_index, "FFFFFF")

    def build(self) -> "HabitTrackerGenerator":
        """Build the full tracker structure in the workbook."""
        self._build_title()
        self._build_headers()
        self._build_habit_rows()
        self._build_summary_section()
        self._adjust_column_widths()
        return self

    def _build_title(self):
        ws = self.ws
        month_name = calendar.month_name[self.month]
        ws["A1"] = f"({month_name}) {self.year} Habit Tracker"
        ws["A1"].font = self._font("000000", bold=True, size=16)
        ws.merge_cells("A1:AF1")
        ws["A1"].alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[1].height = 30

    def _build_headers(self):
        ws = self.ws
        # Week group headers (row 9)
        week_starts = [1, 8, 15, 22, 29]
        week_labels = ["Week 1", "Week 2", "Week 3", "Week 4", "Week 5"]
        cols = ["B", "I", "P", "W", "AD"]
        for i, (col, label) in enumerate(zip(cols, week_labels)):
            cell = ws[f"{col}9"]
            cell.value = label
            cell.font = self._font("000000", bold=True, size=10)
            cell.alignment = Alignment(horizontal="center")

        # Habit column header
        ws["A9"] = "Habits"
        ws["A9"].font = self._font("FFFFFF", bold=True, size=11)
        ws["A9"].fill = self._fill(self.COLORS["header"])
        ws["A9"].alignment = Alignment(horizontal="center")

        # Goal & Progress
        ws["AH9"] = "Goal"
        ws["AI9"] = "Progress"
        for col in ["AH", "AI"]:
            ws[f"{col}9"].font = self._font("FFFFFF", bold=True, size=11)
            ws[f"{col}9"].fill = self._fill(self.COLORS["header"])
            ws[f"{col}9"].alignment = Alignment(horizontal="center")

        # Dates row (row 10)
        ws["A10"] = "Dates"
        ws["A10"].font = self._font("000000", bold=True, size=10)
        for day in range(1, self.num_days + 1):
            col = day + 1  # B=2, C=3, etc.
            cell = ws.cell(row=10, column=col, value=day)
            cell.font = self._font("000000", bold=True, size=10)
            cell.alignment = Alignment(horizontal="center")
            cell.border = self._border()

        # Days of week row (row 11)
        ws["A11"] = "Days"
        ws["A11"].font = self._font("000000", bold=True, size=10)
        first_day = datetime(self.year, self.month, 1)
        for day in range(1, self.num_days + 1):
            col = day + 1
            date_obj = first_day + timedelta(days=day - 1)
            weekday = date_obj.strftime("%a").upper()
            cell = ws.cell(row=11, column=col, value=weekday)
            cell.font = self._font("000000", bold=True, size=9)
            cell.alignment = Alignment(horizontal="center")
            cell.fill = self._fill(self._week_color(day - 1))
            cell.border = self._border()

        # Goal column default
        for row in range(12, 12 + len(self.habits)):
            ws.cell(row=row, column=34, value=self.num_days).font = self._font("000000", size=10)

    def _build_habit_rows(self):
        ws = self.ws
        for i, habit in enumerate(self.habits):
            row = 12 + i
            # Habit name
            cell = ws.cell(row=row, column=1, value=habit)
            cell.font = self._font("000000", bold=True, size=10)
            cell.alignment = Alignment(horizontal="left", indent=1)
            cell.border = self._border()

            # Empty cells for checkboxes (days)
            for day in range(1, self.num_days + 1):
                col = day + 1
                cell = ws.cell(row=row, column=col)
                cell.border = self._border()
                cell.alignment = Alignment(horizontal="center")

            # Progress formula (COUNTIF of TRUE values in the row)
            # openpyxl doesn't support Sparkline natively, but we can embed the formula text
            # as a note or use a bar formula approximation. We'll use a percentage formula.
            start_col = get_column_letter(2)  # B
            end_col = get_column_letter(1 + self.num_days)
            progress_cell = ws.cell(row=row, column=35)
            progress_cell.value = f'=COUNTIF({start_col}{row}:{end_col}{row},TRUE)/AH{row}'
            progress_cell.number_format = numbers.FORMAT_PERCENTAGE_00
            progress_cell.font = self._font("000000", bold=True, size=10)
            progress_cell.alignment = Alignment(horizontal="center")
            progress_cell.border = self._border()

    def _build_summary_section(self):
        ws = self.ws
        habit_count = len(self.habits)
        first_habit_row = 12
        last_habit_row = 11 + habit_count

        # Habits Completed row
        completed_row = last_habit_row + 2
        ws.cell(row=completed_row, column=1, value="Habits Completed").font = self._font("000000", bold=True, size=10)
        for day in range(1, self.num_days + 1):
            col = day + 1
            col_letter = get_column_letter(col)
            formula = f'=COUNTIF({col_letter}{first_habit_row}:{col_letter}{last_habit_row},TRUE)'
            cell = ws.cell(row=completed_row, column=col, value=formula)
            cell.font = self._font("000000", size=10)
            cell.alignment = Alignment(horizontal="center")
            cell.border = self._border()

        # Habits Incomplete row
        incomplete_row = completed_row + 1
        ws.cell(row=incomplete_row, column=1, value="Habits Incomplete").font = self._font("000000", bold=True, size=10)
        for day in range(1, self.num_days + 1):
            col = day + 1
            col_letter = get_column_letter(col)
            formula = f'=COUNTIF({col_letter}{first_habit_row}:{col_letter}{last_habit_row},FALSE)'
            cell = ws.cell(row=incomplete_row, column=col, value=formula)
            cell.font = self._font("000000", size=10)
            cell.alignment = Alignment(horizontal="center")
            cell.border = self._border()

        # Total formulas
        total_col = 34
        ws.cell(row=completed_row, column=total_col, value=f'=SUM(B{completed_row}:{get_column_letter(1+self.num_days)}{completed_row})')
        ws.cell(row=incomplete_row, column=total_col, value=f'=SUM(B{incomplete_row}:{get_column_letter(1+self.num_days)}{incomplete_row})')

        # Weekly summary
        week_row = incomplete_row + 1
        ws.cell(row=week_row, column=1, value="Weekly Completed").font = self._font("000000", bold=True, size=10)
        week_ranges = [(2, 8), (9, 15), (16, 22), (23, 29), (30, 32)]
        for start, end in week_ranges:
            if start <= 1 + self.num_days:
                end = min(end, 1 + self.num_days)
                col = start
                start_letter = get_column_letter(start)
                end_letter = get_column_letter(end)
                formula = f'=SUM({start_letter}{completed_row}:{end_letter}{completed_row})'
                cell = ws.cell(row=week_row, column=col, value=formula)
                cell.font = self._font("000000", size=10)
                cell.alignment = Alignment(horizontal="center")
                cell.border = self._border()

        # Percentage row
        pct_row = week_row + 1
        ws.cell(row=pct_row, column=1, value="Completion %").font = self._font("000000", bold=True, size=10)
        for day in range(1, self.num_days + 1):
            col = day + 1
            col_letter = get_column_letter(col)
            formula = f'={col_letter}{completed_row}/({col_letter}{completed_row}+{col_letter}{incomplete_row})'
            cell = ws.cell(row=pct_row, column=col, value=formula)
            cell.number_format = numbers.FORMAT_PERCENTAGE_00
            cell.font = self._font("000000", size=10)
            cell.alignment = Alignment(horizontal="center")
            cell.border = self._border()

    def _adjust_column_widths(self):
        ws = self.ws
        ws.column_dimensions["A"].width = 22
        for col in range(2, 33):
            ws.column_dimensions[get_column_letter(col)].width = 5
        ws.column_dimensions["AH"].width = 8
        ws.column_dimensions["AI"].width = 10

    def save(self, path: str):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        self.wb.save(path)
        return path


if __name__ == "__main__":
    habits = [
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
    gen = HabitTrackerGenerator(2026, 1, habits)
    gen.build().save("data/habit_tracker_template.xlsx")
    print("Template saved to data/habit_tracker_template.xlsx")
