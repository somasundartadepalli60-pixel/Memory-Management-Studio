import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_capacity_first_2026(self):
        r = simulate({'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 24, 'release': 35, 'compact': True, 'steps': 100, 'seed': 2026})
        for event in r['events']:
            blocks = event['blocks']
            self.assertEqual(event['used'] + event['free'], 128)
            self.assertEqual(sum(b['size'] for b in blocks), event['used'])
            self.assertTrue(all(b['start'] >= 0 and b['start'] + b['size'] <= 128 for b in blocks))
            self.assertTrue(all(a['start'] + a['size'] <= b['start'] for a, b in zip(blocks, blocks[1:])))
            self.assertGreaterEqual(event['fragmentation'], 0)
            self.assertLessEqual(event['fragmentation'], 100)
        s = r['summary']
        self.assertEqual(s['allocated'] + s['released'] + s['failed'], 100)

