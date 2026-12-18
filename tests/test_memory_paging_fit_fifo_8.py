import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_paging_fit_fifo_8(self):
        r = simulate({'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 8, 'trace': [0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7], 'write': 0})
        s = r['summary']
        self.assertEqual(s['faults'], 8)
        self.assertEqual(s['hits'], 24)
        self.assertEqual(s['evictions'], 0)
        self.assertEqual(s['writebacks'], 0)
        self.assertEqual(s['hit_rate'], 75.0)

