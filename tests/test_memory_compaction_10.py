import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_10(self):
        blocks = [{'id': 1, 'start': 10, 'size': 10}, {'id': 2, 'start': 40, 'size': 20}]
        moved = pack(blocks)
        self.assertEqual(moved, 30)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 10)
        self.assertEqual(holes(blocks, 80), [(30, 50)])
        self.assertEqual(memory_stats(blocks, 80)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

