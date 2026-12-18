import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_6(self):
        blocks = [{'id': 1, 'start': 6, 'size': 6}, {'id': 2, 'start': 24, 'size': 12}]
        moved = pack(blocks)
        self.assertEqual(moved, 18)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 6)
        self.assertEqual(holes(blocks, 48), [(18, 30)])
        self.assertEqual(memory_stats(blocks, 48)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

