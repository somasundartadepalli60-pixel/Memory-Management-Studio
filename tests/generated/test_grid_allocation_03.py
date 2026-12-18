"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class GridTests(unittest.TestCase):

    def test_case_0360(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0361(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0362(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0363(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0364(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0365(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0366(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0367(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0368(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0369(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0370(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0371(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0372(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0373(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0374(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0375(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0376(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0377(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0378(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0379(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0380(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0381(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0382(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0383(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0384(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0385(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0386(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0387(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0388(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0389(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0390(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0391(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0392(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0393(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0394(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0395(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0396(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0397(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0398(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0399(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0400(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0401(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0402(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0403(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0404(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0405(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0406(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0407(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0408(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0409(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0410(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0411(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0412(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0413(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 24, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0414(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0415(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0416(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0417(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0418(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0419(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0420(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0421(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0422(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0423(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0424(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0425(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0426(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0427(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0428(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0429(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0430(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0431(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 24, 'max_size': 64, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0432(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0433(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0434(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0435(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0436(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0437(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0438(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0439(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0440(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0441(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0442(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0443(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0444(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0445(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0446(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0447(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0448(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0449(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 2, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0450(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0451(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0452(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0453(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0454(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0455(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0456(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0457(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0458(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0459(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0460(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0461(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0462(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0463(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0464(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0465(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0466(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0467(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 8, 'release': 80, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0468(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0469(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0470(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0471(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0472(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0473(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 0, 'compact': True, 'seed': 99, 'steps': 24}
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

    def test_case_0474(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 0, 'steps': 24}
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

    def test_case_0475(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 7, 'steps': 24}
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

    def test_case_0476(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': False, 'seed': 99, 'steps': 24}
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

    def test_case_0477(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 0, 'steps': 24}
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

    def test_case_0478(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 7, 'steps': 24}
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

    def test_case_0479(self):
        c = {'mode': 'allocation', 'strategy': 'best', 'capacity': 64, 'max_size': 24, 'release': 35, 'compact': True, 'seed': 99, 'steps': 24}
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
