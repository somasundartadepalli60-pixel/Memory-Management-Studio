import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_11(self):
        blocks = [{'id': 1, 'start': 11, 'size': 11}, {'id': 2, 'start': 44, 'size': 22}]
        moved = pack(blocks)
        self.assertEqual(moved, 33)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 11)
        self.assertEqual(holes(blocks, 88), [(33, 55)])
        self.assertEqual(memory_stats(blocks, 88)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

