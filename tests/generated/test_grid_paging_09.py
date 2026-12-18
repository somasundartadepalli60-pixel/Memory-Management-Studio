"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class GridTests(unittest.TestCase):

    def test_case_1080(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1081(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1082(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1083(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1084(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1085(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1086(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1087(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1088(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1089(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1090(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1091(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1092(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1093(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1094(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1095(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1096(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1097(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1098(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1099(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1100(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1101(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1102(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1103(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1104(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1105(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1106(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1107(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1108(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1109(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1110(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1111(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1112(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1113(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1114(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1115(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 2, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1116(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1117(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1118(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1119(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1120(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1121(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1122(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1123(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1124(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1125(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1126(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1127(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1128(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1129(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1130(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1131(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1132(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1133(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1134(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1135(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1136(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1137(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1138(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1139(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1140(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1141(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1142(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1143(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1144(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1145(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1146(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1147(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1148(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1149(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1150(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1151(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 6, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1152(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1153(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1154(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1155(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1156(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1157(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1158(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1159(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1160(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1161(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1162(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1163(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1164(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1165(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1166(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1167(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1168(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1169(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1170(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1171(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1172(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1173(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1174(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1175(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'scan', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1176(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1177(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1178(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1179(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1180(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1181(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1182(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1183(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1184(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1185(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1186(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1187(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 3, 'pages': 12, 'pattern': 'random', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1188(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1189(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1190(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 0, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1191(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1192(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1193(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 20, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1194(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1195(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1196(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 60, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1197(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1198(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)

    def test_case_1199(self):
        c = {'mode': 'paging', 'strategy': 'clock', 'frames': 8, 'pages': 2, 'pattern': 'local', 'write': 100, 'seed': 99, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)
