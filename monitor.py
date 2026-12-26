"""Screen hourly power readings against prior weeks at the same hour."""
import csv
import sys
from collections import defaultdict, deque
from datetime import datetime, timedelta
from math import isfinite
from statistics import median

def detect(rows, floor=0.5):
    history = defaultdict(lambda: deque(maxlen=8))
    previous = None
    for stamp, value in rows:
        time = datetime.fromisoformat(stamp)
        kw = float(value)
        if not isfinite(kw) or kw < 0:
            raise ValueError(f"Invalid demand at {stamp}")
        if previous is not None and time - previous != timedelta(hours=1):
            raise ValueError(f"Expected consecutive hours at {stamp}")
        previous = time
        window = history[time.weekday(), time.hour]
        if len(window) >= 4:
            center = median(window)
            mad = median(abs(v - center) for v in window)
            if abs(kw - center) > max(floor, 4 * 1.4826 * mad):
                yield stamp, kw, round(center, 3), round(kw - center, 3)
        window.append(kw)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as source:
        reader = csv.reader(source)
        if next(reader, None) != ["timestamp", "kw"]:
            raise ValueError("Expected timestamp,kw")
        writer = csv.writer(sys.stdout)
        writer.writerow(["timestamp", "kw", "baseline_kw", "delta_kw"])
        writer.writerows(detect(reader))
