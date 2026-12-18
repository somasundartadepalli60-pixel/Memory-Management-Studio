"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class GridTests(unittest.TestCase):

    def test_case_0000(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0001(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0002(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0003(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0004(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0005(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0006(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0007(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0008(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0009(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0010(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0011(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0012(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0013(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0014(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0015(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0016(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0017(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0018(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0019(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0020(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0021(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0022(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0023(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 2, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0024(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0025(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0026(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0027(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0028(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0029(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0030(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0031(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0032(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0033(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0034(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0035(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0036(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0037(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0038(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0039(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0040(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0041(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0042(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0043(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0044(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0045(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0046(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0047(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 8, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0048(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0049(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0050(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0051(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0052(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0053(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0054(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0055(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0056(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0057(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0058(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0059(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0060(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0061(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0062(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0063(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0064(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0065(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0066(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0067(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0068(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0069(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0070(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0071(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 8, 'max_size': 24, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0072(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0073(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0074(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0075(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0076(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0077(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0078(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0079(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0080(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0081(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0082(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0083(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0084(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0085(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0086(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0087(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0088(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0089(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0090(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0091(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0092(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0093(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0094(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0095(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 2, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0096(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0097(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0098(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0099(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0100(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0101(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 1, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0102(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0103(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0104(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0105(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0106(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0107(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 4, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0108(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0109(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0110(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0111(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0112(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0113(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 8, 'release': 90, 'seed': 7, 'steps': 24}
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

    def test_case_0114(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 0, 'seed': 0, 'steps': 24}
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

    def test_case_0115(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 0, 'seed': 7, 'steps': 24}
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

    def test_case_0116(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 40, 'seed': 0, 'steps': 24}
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

    def test_case_0117(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 40, 'seed': 7, 'steps': 24}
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

    def test_case_0118(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 90, 'seed': 0, 'steps': 24}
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

    def test_case_0119(self):
        c = {'mode': 'gc', 'strategy': 'sweep', 'capacity': 32, 'max_size': 8, 'interval': 24, 'release': 90, 'seed': 7, 'steps': 24}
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
