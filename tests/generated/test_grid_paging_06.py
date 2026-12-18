"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class GridTests(unittest.TestCase):

    def test_case_0720(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0721(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0722(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0723(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0724(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0725(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0726(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0727(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0728(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0729(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0730(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0731(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0732(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0733(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0734(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0735(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0736(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0737(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0738(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0739(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0740(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0741(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0742(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0743(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0744(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0745(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0746(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0747(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0748(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0749(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0750(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0751(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0752(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0753(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0754(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0755(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0756(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0757(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0758(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0759(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0760(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0761(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0762(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0763(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0764(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0765(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0766(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0767(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0768(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0769(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0770(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0771(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0772(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0773(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0774(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0775(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0776(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0777(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0778(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0779(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0780(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0781(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0782(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0783(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0784(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0785(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0786(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0787(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0788(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0789(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0790(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0791(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0792(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0793(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0794(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0795(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0796(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0797(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0798(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0799(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0800(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0801(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0802(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0803(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0804(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0805(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0806(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0807(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0808(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0809(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0810(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0811(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0812(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0813(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0814(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0815(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0816(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0817(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0818(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0819(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0820(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0821(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0822(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0823(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0824(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0825(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0826(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0827(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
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

    def test_case_0828(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0829(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0830(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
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

    def test_case_0831(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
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

    def test_case_0832(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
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

    def test_case_0833(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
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

    def test_case_0834(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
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

    def test_case_0835(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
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

    def test_case_0836(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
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

    def test_case_0837(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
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

    def test_case_0838(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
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

    def test_case_0839(self):
        c = {'mode': 'paging', 'strategy': 'optimal', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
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
