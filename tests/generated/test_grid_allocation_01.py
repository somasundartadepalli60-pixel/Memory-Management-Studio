"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class GridTests(unittest.TestCase):

    def test_case_0120(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0121(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0122(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0123(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0124(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0125(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0126(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0127(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0128(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0129(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0130(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0131(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0132(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0133(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0134(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0135(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0136(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0137(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0138(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0139(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0140(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0141(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0142(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0143(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0144(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0145(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0146(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0147(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0148(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0149(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0150(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0151(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0152(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0153(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0154(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0155(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0156(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0157(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0158(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0159(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0160(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0161(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0162(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0163(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0164(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0165(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0166(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0167(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0168(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0169(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0170(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0171(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0172(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0173(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0174(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0175(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0176(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0177(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0178(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0179(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0180(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0181(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0182(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0183(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0184(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0185(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0186(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0187(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0188(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0189(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0190(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0191(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0192(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0193(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0194(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0195(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0196(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0197(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0198(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0199(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0200(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0201(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0202(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0203(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0204(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0205(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0206(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0207(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0208(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0209(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0210(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0211(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0212(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0213(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0214(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0215(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 64, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0216(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0217(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0218(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0219(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0220(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0221(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0222(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0223(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0224(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0225(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0226(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0227(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0228(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0229(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0230(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0231(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0232(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0233(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0234(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0235(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0236(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0237(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0238(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0239(self):
        c = {'mode': 'allocation', 'strategy': 'first', 'capacity': 128, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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
