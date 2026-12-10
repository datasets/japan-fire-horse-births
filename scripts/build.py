#!/usr/bin/env python3
"""Rebuild tidy story inputs from frozen MHLW PDFs; requires Poppler pdftotext."""
import csv, json, pathlib, re, subprocess
ROOT=pathlib.Path(__file__).resolve().parent.parent
SRC=ROOT/'archive'
for name in ['historical-2025','annual-2025','preliminary-2026-09']:
    subprocess.run(['pdftotext','-layout',str(SRC/f'{name}.pdf'),str(SRC/f'{name}.txt')],check=True)
text=(SRC/'historical-2025.txt').read_text().replace('平成 元 年','1').replace('令和 元 年','1')
rows={}
for line in text.splitlines():
    m=re.match(r'^(19\d{2}|20\d{2})\s+[＊*]?\s*\d+\s{2,}(\d[\d ]*?)\s{2,}',line)
    if m:
        year=int(m[1]); number=int(m[2].replace(' ',''))
        if 1947<=year<=2025 and number>100000 and year not in rows:
            rows[year]=number
assert set(rows)==set(range(1947,2026)), sorted(set(range(1947,2026))-set(rows))
final=(SRC/'annual-2025.txt').read_text()
m=re.search(r'出\s*生（人）\s+(\d[\d ]*?)\s{2,}(\d[\d ]*?)\s{2,}',final)
assert m, 'Final births line not found'
rows[2025]=int(m[1].replace(' ',''))
assert rows[2024]==int(m[2].replace(' ',''))
assert rows[1966]==1360974 and rows[2025]==671270
with (ROOT/'data/annual.csv').open('w') as f:
    w=csv.writer(f,lineterminator="\n");w.writerow(['year','births','population','coverage','status'])
    for y,v in sorted(rows.items()):w.writerow([y,v,'Japanese nationals in Japan','Excludes Okinawa' if y<=1972 else 'Includes Okinawa','final'])
p=(SRC/'preliminary-2026-09.txt').read_text()
m=re.search(r'出\s*生\s+(523\s+304)\s+(525\s+064)',p)
assert m,'Matched January–September source line missing'
recent={2026:int(m[1].replace(' ','')),2025:int(m[2].replace(' ',''))}
with (ROOT/'data/preliminary.csv').open('w') as f:
    w=csv.writer(f,lineterminator="\n");w.writerow(['year','period','births','population','status'])
    for y,v in sorted(recent.items()):w.writerow([y,'January-September',v,'Survey forms: Japanese and foreign nationals in Japan; Japanese abroad; includes prior-year events','preliminary'])
stats={'annual_1965':rows[1965],'annual_1966':rows[1966],'annual_1967':rows[1967],'annual_2025':rows[2025],'decline_1966_pct':100*(rows[1966]/rows[1965]-1),'rebound_1967_pct':100*(rows[1967]/rows[1966]-1),'annual_2025_as_pct_1966':100*rows[2025]/rows[1966],'jan_sep_2025':recent[2025],'jan_sep_2026':recent[2026],'jan_sep_change_pct':100*(recent[2026]/recent[2025]-1)}
(SRC/'calculations.json').write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps(stats,indent=2))
