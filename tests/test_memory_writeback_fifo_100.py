import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_writeback_fifo_100(self):
        r = simulate({'mode': 'paging', 'strategy': 'fifo', 'frames': 1, 'pages': 2, 'trace': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1], 'write': 100})
        s = r['summary']
        self.assertEqual(s['faults'], 100)
        self.assertEqual(s['hits'], 0)
        self.assertEqual(s['evictions'], 99)
        self.assertEqual(s['writebacks'], 99)
        self.assertTrue(all(e['dirty_victim'] for e in r['events'][1:]))

