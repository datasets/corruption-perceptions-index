# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, statistics as st
r=list(csv.DictReader(open('data/cpi-2012-2025.csv')))
s={(x['iso3'],x['year']): int(x['score']) for x in r}
for c in ('USA','GBR','FRA','TUR','DNK'): print(c, [s.get((c,str(y))) for y in range(2012,2026)])
for y in ('2012','2025'):
    v=[int(x['score']) for x in r if x['year']==y]; print(y, round(st.mean(v),2), sum(t<50 for t in v), len(v))
print(sorted([(int(x['score']),x['country']) for x in r if x['year']=='2025'])[:4], sorted([(int(x['score']),x['country']) for x in r if x['year']=='2025'])[-3:])
PY
```

Expected: USA 76 (2015) -> 64 (2025, lowest); GBR 82 (2017) -> 70 (lowest); FRA 66 (lowest); Turkey 49 -> 31 (largest fall among countries scored in both 2012 and 2025); average 43.27 (2012), 42.47 (2025); below 50: 123/176 (70%), 123/182 (68%). 2025 top Denmark 89, Finland 88, Singapore 84; bottom Somalia 9, South Sudan 9, Venezuela 10. 13 source columns in the 2025 sheet.
