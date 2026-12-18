import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_collection_generational_1(self):
        r = simulate({'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 12, 'release': 40, 'interval': 1, 'steps': 100, 'seed': 42})
        s = r['summary']
        self.assertEqual(s['allocated'] + s['failed'], 100)
        self.assertGreaterEqual(s['collections'], 100)
        previous = 0
        for event in r['events']:
            blocks = event['blocks']
            ids = {b['id'] for b in blocks}
            self.assertEqual(event['used'] + event['free'], 128)
            self.assertTrue(set(event['roots']).issubset(ids))
            self.assertTrue(all(set(b['refs']).issubset(ids) for b in blocks))
            self.assertEqual(event['garbage'], sum(b['size'] for b in blocks if not b['reachable']))
            self.assertGreaterEqual(event['reclaimed'], previous)
            previous = event['reclaimed']
        self.assertEqual(s['reclaimed'], previous)
        self.assertEqual(s['live_objects'], len(r['events'][-1]['blocks']))

