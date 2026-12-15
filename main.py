import os

ENTRY = """Google Sheets — instant pivot summary
Paste in D1 (keep D:G clear):
=QUERY(A2:B,"select A,sum(B),count(A),avg(B) where A is not null group by A order by A label A 'Item',sum(B) 'Total',count(A) 'Rows',avg(B) 'Avg'",0)

Example (A1:B1 = Item|Qty, data A2:B7):
Apple|3
Pear|5
Apple|2
(blank)|9
Pear|1
Mango|4
Result D1:G4:
Item|Total|Rows|Avg
Apple|5|2|2.5
Mango|4|1|4
Pear|6|2|3

Use when: rows keep landing in A:B and you need per-item totals without rebuilding a pivot or dragging SUMIFs — open-ended A2:B absorbs new rows.

Checklist:
- #REF!: something blocks the spill in D:G; clear it.
- Total/Avg too low: B stored as text is ignored by sum/avg, yet Rows counts it; reformat B as Number. Empty B also skips Avg.
- Blank item missing: intended — 'A is not null' drops it (the 9 above).
- 'Apple ' vs 'Apple' = two groups: trim spaces at the source.
- Semicolon locale: make only the two outside-quote commas semicolons; inside-string commas stay.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
