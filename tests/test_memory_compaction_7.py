import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_7(self):
        blocks = [{'id': 1, 'start': 7, 'size': 7}, {'id': 2, 'start': 28, 'size': 14}]
        moved = pack(blocks)
        self.assertEqual(moved, 21)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 7)
        self.assertEqual(holes(blocks, 56), [(21, 35)])
        self.assertEqual(memory_stats(blocks, 56)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

