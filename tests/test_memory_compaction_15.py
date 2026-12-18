import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_15(self):
        blocks = [{'id': 1, 'start': 15, 'size': 15}, {'id': 2, 'start': 60, 'size': 30}]
        moved = pack(blocks)
        self.assertEqual(moved, 45)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 15)
        self.assertEqual(holes(blocks, 120), [(45, 75)])
        self.assertEqual(memory_stats(blocks, 120)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

