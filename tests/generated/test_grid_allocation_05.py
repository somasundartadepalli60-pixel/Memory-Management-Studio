"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class GridTests(unittest.TestCase):

    def test_case_0600(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0601(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0602(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0603(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0604(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0605(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0606(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0607(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0608(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0609(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0610(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0611(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0612(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0613(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0614(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0615(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0616(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0617(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0618(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0619(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0620(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0621(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0622(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0623(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0624(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0625(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0626(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0627(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0628(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0629(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0630(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0631(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0632(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0633(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0634(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0635(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0636(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0637(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0638(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0639(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0640(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0641(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0642(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0643(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0644(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0645(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0646(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0647(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0648(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0649(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0650(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0651(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0652(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0653(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0654(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0655(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0656(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0657(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0658(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0659(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0660(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0661(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0662(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0663(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0664(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0665(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0666(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0667(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0668(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0669(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0670(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0671(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0672(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0673(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0674(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0675(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0676(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0677(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0678(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0679(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0680(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0681(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0682(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0683(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0684(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0685(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0686(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0687(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0688(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0689(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0690(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0691(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0692(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0693(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0694(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0695(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0696(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0697(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0698(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0699(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0700(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0701(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0702(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0703(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0704(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0705(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0706(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0707(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0708(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0709(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0710(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0711(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0712(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0713(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0714(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0715(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0716(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0717(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0718(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])

    def test_case_0719(self):
        c = {'mode': 'allocation', 'strategy': 'worst', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])
