import unittest
from engine import simulate, compare, holes, pack, reachable

class EngineTests(unittest.TestCase):
    def test_known_fifo_lru_optimal(self):
        trace=[7,0,1,2,0,3,0,4,2,3,0,3,2]
        base=dict(mode='paging',frames=3,pages=8,trace=trace)
        for policy,expected in [('fifo',10),('lru',9),('optimal',7)]:
            self.assertEqual(simulate(dict(base,strategy=policy))['summary']['faults'],expected)

    def test_single_frame_dirty_eviction(self):
        r=simulate(dict(mode='paging',frames=1,pages=2,trace=[0,0,1,1,0],write=100))
        self.assertEqual(r['summary']['hits'],2)
        self.assertEqual(r['summary']['writebacks'],2)

    def test_holes_pack(self):
        b=[dict(start=2,size=3),dict(start=8,size=2)]
        self.assertEqual(holes(b,12),[(0,2),(5,3),(10,2)])
        self.assertEqual(pack(b),5)
        self.assertEqual(holes(b,12),[(5,7)])

    def test_reachability_cycles(self):
        graph={1:{'refs':[2]},2:{'refs':[1]},3:{'refs':[3]}}
        self.assertEqual(reachable(graph,{1}),{1,2})
        self.assertEqual(reachable(graph,set()),set())

    def test_invalid_inputs(self):
        for c in [None, {'mode':'paging','trace':[999]}, {'mode':'gc','capacity':0},
                  {'mode':'allocation','compact':1}, {'mode':'paging','frames':True},
                  {'mode':'paging','steps':201}, {'mode':'gc','strategy':'fifo'}]:
            with self.subTest(c=c), self.assertRaises(ValueError):
                simulate(c)

    def test_compare_same_workload(self):
        c=dict(mode='paging',frames=3,pages=8,seed=42)
        r=compare(c)
        self.assertEqual(len(r),4)
        self.assertEqual(len({a['summary']['hits']+a['summary']['faults'] for a in r}),1)
        self.assertLessEqual(r[2]['summary']['faults'],min(x['summary']['faults'] for x in r))

    def test_repeatability(self):
        for mode in ['allocation','paging','gc']:
            c=dict(mode=mode,seed=91)
            self.assertEqual(simulate(c),simulate(c))
