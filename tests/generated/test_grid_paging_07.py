"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class GridTests(unittest.TestCase):

    def test_case_0840(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0841(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0842(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0843(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0844(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0845(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0846(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0847(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0848(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0849(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0850(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0851(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0852(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0853(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0854(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0855(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0856(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0857(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0858(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0859(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0860(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0861(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0862(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0863(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0864(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0865(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0866(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0867(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0868(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0869(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0870(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0871(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0872(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0873(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0874(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0875(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0876(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0877(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0878(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0879(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0880(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0881(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0882(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0883(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0884(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0885(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0886(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0887(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0888(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0889(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0890(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0891(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0892(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0893(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0894(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0895(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0896(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0897(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0898(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0899(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0900(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0901(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0902(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0903(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0904(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0905(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0906(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0907(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0908(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0909(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0910(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0911(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0912(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0913(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0914(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0915(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0916(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0917(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0918(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0919(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0920(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0921(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0922(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0923(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0924(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0925(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0926(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0927(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0928(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0929(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0930(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0931(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0932(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0933(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0934(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0935(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0936(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0937(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0938(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0939(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0940(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0941(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0942(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0943(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0944(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0945(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0946(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0947(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0948(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0949(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0950(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0951(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0952(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0953(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0954(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0955(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0956(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0957(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0958(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0959(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 8, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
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
