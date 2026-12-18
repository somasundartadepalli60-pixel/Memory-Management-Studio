"""Generate reproducible, executable configuration-grid regression tests."""
from itertools import product
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'tests'/'generated'
ROOT.mkdir(parents=True,exist_ok=True)
for p in ROOT.glob('test_grid_*.py'):
    p.unlink()

def allocation_cases():
    for strategy,capacity,max_size,release,compact,seed in product(
        ('first','best','worst','next'),(8,24,64,128),(2,8,24,64),(0,35,80),(False,True),(0,7,99)):
        yield dict(mode='allocation',strategy=strategy,capacity=capacity,max_size=max_size,
                   release=release,compact=compact,seed=seed,steps=24)

def paging_cases():
    for strategy,frames,pages,pattern,write,seed in product(
        ('fifo','lru','optimal','clock'),(1,3,8),(2,6,12),('local','scan','random'),(0,20,60,100),(0,7,99)):
        yield dict(mode='paging',strategy=strategy,frames=frames,pages=pages,
                   pattern=pattern,write=write,seed=seed,steps=24)

def gc_cases():
    for strategy,capacity,max_size,interval,release,seed in product(
        ('sweep','compact','generational'),(8,32,128),(2,8,24),(1,4,8,24),(0,40,90),(0,7)):
        yield dict(mode='gc',strategy=strategy,capacity=capacity,max_size=max_size,
                   interval=interval,release=release,seed=seed,steps=24)

ALLOCATION = """
        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['allocated'] + s['failed'] + s['released'], c['steps'])
        self.assertEqual(len(events[-1]['blocks']), s['allocated'] - s['released'])
        self.assertEqual(s['used'], events[-1]['used'])
        self.assertGreaterEqual(s['moved'], 0)
        if not c['compact']:
            self.assertEqual(s['compactions'], 0)
        for i, e in enumerate(events, 1):
            self.assertEqual(e['step'], i)
            self.assertEqual(e['used'] + e['free'], c['capacity'])
            self.assertEqual(e['used'], sum(b['size'] for b in e['blocks']))
            self.assertGreaterEqual(e['fragmentation'], 0)
            self.assertLessEqual(e['fragmentation'], 100)
            end = 0
            for b in e['blocks']:
                self.assertGreaterEqual(b['start'], end)
                self.assertGreater(b['size'], 0)
                end = b['start'] + b['size']
                self.assertLessEqual(end, c['capacity'])
            self.assertLessEqual(e['largest_hole'], e['free'])
"""
PAGING = """
        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['hits'] + s['faults'], c['steps'])
        self.assertEqual(s['evictions'], sum(e['victim'] is not None for e in events))
        self.assertEqual(s['writebacks'], sum(e['dirty_victim'] for e in events))
        self.assertEqual(s['hits'], sum(e['hit'] for e in events))
        self.assertEqual(s['hit_rate'], round(100*s['hits']/c['steps'],2))
        previous = set()
        for i,e in enumerate(events,1):
            pages = [b['page'] for b in e['frames'] if b is not None]
            self.assertEqual(e['step'], i)
            self.assertEqual(len(e['frames']), c['frames'])
            self.assertEqual(len(pages), len(set(pages)))
            self.assertIn(e['page'], pages)
            self.assertEqual(e['hit'], e['page'] in previous)
            self.assertEqual(e['hits'] + e['faults'], i)
            self.assertTrue(all(0 <= p < c['pages'] for p in pages))
            if e['victim'] is not None:
                self.assertIn(e['victim'], previous)
                self.assertNotIn(e['victim'], pages)
            previous = set(pages)
"""
GC = """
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
"""

total=0
for name,cases,assertions in [('allocation',allocation_cases(),ALLOCATION),
                              ('paging',paging_cases(),PAGING),('gc',gc_cases(),GC)]:
    for i,c in enumerate(cases):
        file=ROOT/f'test_grid_{name}_{i//120:02d}.py'
        if i%120==0:
            file.write_text('"""Generated configuration grid. Regenerate with tools/generate_benchmarks.py."""\nimport unittest\nfrom engine import simulate\n\nclass GridTests(unittest.TestCase):\n')
        with file.open('a') as f:
            f.write(f'\n    def test_case_{i:04d}(self):\n        c = {c!r}\n        r = simulate(c)\n        events = r["events"]\n        s = r["summary"]\n')
            f.write(assertions.rstrip()+'\n')
        total+=1
print(f'Generated {total} executable benchmark cases.')
