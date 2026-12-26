from monitor import detect, datetime, timedelta
import unittest

class MonitorTests(unittest.TestCase):
    def test_spike(self):
        rows = [((datetime(2026,1,1)+timedelta(hours=i)).isoformat(), 3) for i in range(673)]
        self.assertEqual(list(detect(rows)), [])
        rows[-1] = rows[-1][0], 7
        self.assertEqual(list(detect(rows)), [(rows[-1][0], 7, 3, 4)])

    def test_gap(self):
        with self.assertRaises(ValueError):
            list(detect([("2026-01-01", 1), ("2026-01-02", 1)]))
