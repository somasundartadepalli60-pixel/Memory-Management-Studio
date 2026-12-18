"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class GridTests(unittest.TestCase):

    def test_case_0120(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0121(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0122(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0123(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0124(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0125(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0126(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0127(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0128(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0129(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0130(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0131(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0132(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0133(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0134(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0135(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0136(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0137(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0138(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0139(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0140(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0141(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0142(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0143(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0144(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0145(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0146(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0147(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0148(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0149(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0150(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0151(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0152(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0153(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0154(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0155(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0156(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0157(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0158(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0159(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0160(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0161(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0162(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0163(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0164(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0165(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0166(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0167(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0168(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0169(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0170(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0171(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0172(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0173(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0174(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0175(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0176(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0177(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0178(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0179(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0180(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0181(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0182(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0183(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0184(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0185(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0186(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0187(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0188(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0189(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0190(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0191(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0192(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0193(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0194(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0195(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0196(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0197(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0198(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0199(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0200(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0201(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0202(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0203(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0204(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0205(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0206(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0207(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0208(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0209(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0210(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0211(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0212(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0213(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0214(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0215(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0216(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0217(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0218(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0219(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0220(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0221(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0222(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0223(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0224(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0225(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0226(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0227(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0228(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0229(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0230(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0231(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0232(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0233(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0234(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0235(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0236(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0237(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0238(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_0239(self):
        c = {'mode': 'paging', 'strategy': 'fifo', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)
