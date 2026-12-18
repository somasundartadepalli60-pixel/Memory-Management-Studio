"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class GridTests(unittest.TestCase):

    def test_case_0480(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0481(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0482(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0483(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0484(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0485(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0486(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0487(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0488(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0489(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0490(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0491(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0492(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0493(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0494(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0495(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0496(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0497(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0498(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0499(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0500(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0501(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0502(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0503(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0504(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0505(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0506(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0507(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0508(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0509(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0510(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0511(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0512(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0513(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0514(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0515(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0516(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0517(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0518(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0519(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0520(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0521(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0522(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0523(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0524(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0525(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0526(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0527(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0528(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0529(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0530(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0531(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0532(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0533(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0534(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0535(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0536(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0537(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0538(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0539(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0540(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0541(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0542(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0543(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0544(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0545(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0546(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0547(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0548(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0549(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0550(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0551(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0552(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0553(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0554(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0555(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0556(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0557(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0558(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0559(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0560(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0561(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0562(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0563(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0564(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0565(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0566(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0567(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0568(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0569(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0570(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0571(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0572(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0573(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0574(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0575(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 32, 'max_size': 24, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0576(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0577(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0578(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0579(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0580(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0581(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0582(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0583(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0584(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0585(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0586(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0587(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0588(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0589(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0590(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0591(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0592(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0593(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0594(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0595(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0596(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0597(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0598(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])

    def test_case_0599(self):
        c = {'mode': 'gc', 'strategy': 'generational', 'capacity': 128, 'max_size': 2, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
        r = simulate(c)
        events = r["events"]
        s = r["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'], c['steps'])
        self.assertGreaterEqual(s['collections'], c['steps']//c['interval'])
        self.assertEqual(s['reclaimed'], events[-1]['reclaimed'])
        self.assertEqual(s['live_objects'], len(events[-1]['blocks']))
        self.assertEqual(s['roots'], len(events[-1]['roots']))
        previous = 0
        for i,e in enumerate(events,1):
            ids = {b['id'] for b in e['blocks']}
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertEqual(e['garbage'], sum(b['size'] for b in e['blocks'] if not b['reachable']))
            self.assertTrue(set(e['roots']) <= ids)
            self.assertGreaterEqual(e['reclaimed'], previous)
            previous = e['reclaimed']
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertTrue(set(b['refs']) <= ids)
                self.assertEqual(b['root'], b['id'] in e['roots'])
                if b['root']:
                    self.assertTrue(b['reachable'])
                end = b['start'] + b['size']
                self.assertLessEqual(end,c['capacity'])
