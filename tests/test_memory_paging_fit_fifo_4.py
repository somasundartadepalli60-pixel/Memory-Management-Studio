import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_paging_fit_fifo_4(self):
        r = simulate({'mode': 'paging', 'strategy': 'fifo', 'frames': 4, 'pages': 4, 'trace': [0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 2, 3], 'write': 0})
        s = r['summary']
        self.assertEqual(s['faults'], 4)
        self.assertEqual(s['hits'], 12)
        self.assertEqual(s['evictions'], 0)
        self.assertEqual(s['writebacks'], 0)
        self.assertEqual(s['hit_rate'], 75.0)

