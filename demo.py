import csv
import random
import sys
from datetime import datetime, timedelta

rng = random.Random(12)
writer = csv.writer(sys.stdout)
writer.writerow(["timestamp", "kw"])
for i in range(8 * 168):
    t = datetime(2026, 1, 5) + timedelta(hours=i)
    load = 2 + 3 * (8 <= t.hour < 18 and t.weekday() < 5)
    load += {900: 4, 1100: -1.5}.get(i, 0)
    writer.writerow([t.isoformat(), round(load + rng.uniform(-.15, .15), 3)])
