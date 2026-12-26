# Grid Watch

Find unexpected changes in hourly electricity demand without a cloud service. The streaming detector compares each reading with the same weekday and hour over up to eight prior weeks. A Tuesday afternoon is compared with other Tuesday afternoons, so normal weekend dips do not trigger alarms.

## Try the synthetic building

Use Python 3.11 with the standard library.

```sh
python demo.py > sample.csv
python monitor.py sample.csv > alerts.csv
python -m unittest
```

The demo injects a 4 kW spike and a 1.5 kW drop. Compare the output with [the reference alerts](alerts.csv). The sample is synthetic and cannot establish performance on real buildings.

## Use your own readings

Supply timestamp,kw columns with consecutive hourly ISO timestamps in UTC and nonnegative average power in kilowatts. Missing hours stop the scan. Keep private meter data out of version control.

After four weeks of warm-up, flag deviations from the median larger than both 0.5 kW and four scaled median absolute deviations. The floor prevents tiny fluctuations from triggering alerts when historical demand is flat. At most 1,344 prior readings are retained. Holidays and sustained changes in occupancy may produce false alarms.

## Data and implementation credits

The sample readings come from demo.py using a fixed random seed and a simulated weekday schedule. No private meter records or external datasets are used. The detector implements a standard median absolute deviation method with Python’s standard library. Code, tests and documentation were prepared with ChatGPT.
