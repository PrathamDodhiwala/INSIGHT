import csv,json
from collections import defaultdict
from pathlib import Path
rows=[(i, ['North','South','West'][i%3], 100+(i*17)%500) for i in range(180)]
with open('transactions.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['id','region','amount']);w.writerows(rows)
totals=defaultdict(int)
for _,r,a in rows:totals[r]+=a
with open('summary.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['region','total']);w.writerows(totals.items())
assert sum(totals.values())==sum(r[2] for r in rows)
bars=''.join(f'<p>{r} <b>{v:,}</b></p><div style="background:#167d8d;height:28px;width:{v/max(totals.values())*100}%"></div>' for r,v in totals.items())
Path('dashboard.html').write_text(f'<html><meta charset="utf-8"><body style="font:18px Arial;background:#eef4f6;padding:48px"><main style="max-width:720px;margin:auto;background:white;padding:36px;border-radius:18px"><h1>INSIGHT | Regional activity</h1><h2>{len(rows)} transactions · {sum(totals.values()):,} total</h2>{bars}<p>Synthetic demonstration data</p></main></body></html>')
print(json.dumps(dict(records=len(rows),total=sum(totals.values()),regions=dict(totals),reconciled=True)))
