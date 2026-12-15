# Write guide text to /output/entry.txt
import os

TEXT = """Weekly Task Report: Stop Manual Copy-Paste Chores Forever
FORMULA: Paste =FILTER('Raw Data'!A2:E1000,'Raw Data'!E2:E1000="Done") in cell A2 of Sheet "Report". Google Sheets/Excel.
EXAMPLE:
Raw A2:E6:
A2: T1 | John | 3 | $150 | Done
A3: T2 | Jane | 2 | $100 | Open
A4: T3 | Bob  | 5 | $250 | Done
A5: T4 | Ann  | 1 | $75  | Open
A6: T5 | Dan  | 4 | $200 | Done
RESULT A2:E4:
T1 | John | 3 | $150 | Done
T3 | Bob  | 5 | $250 | Done
T5 | Dan  | 4 | $200 | Done
USE: Save 500 rows and 45 minutes every week by automating report generation.
CHECK:
1. Wrong range -> Match input row counts exactly.
2. Text numbers -> Convert column data types.
3. Empty cells -> Filter condition excludes blanks.
4. Blocked spill -> Clear existing cells in Report.
5. Locale sep -> Use semicolons if region needs."""

output_dir = os.sep.join(["", "output"])
os.makedirs(output_dir, exist_ok=True)
file_path = output_dir + os.sep + "entry.txt"

with open(file_path, "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
