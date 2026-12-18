import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_release_first_100(self):
        r = simulate({'mode': 'allocation', 'strategy': 'first', 'capacity': 32, 'max_size': 1, 'release': 100, 'steps': 100})
        s = r['summary']
        self.assertEqual(s['allocated'], 50)
        self.assertEqual(s['released'], 50)
        self.assertEqual(s['failed'], 0)
        self.assertEqual(s['used'], 0)
        self.assertEqual(s['free'], 32)
        for event in r['events']:
            self.assertEqual(event['used'], event['step'] % 2)

