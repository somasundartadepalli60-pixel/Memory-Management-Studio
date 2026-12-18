import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_12(self):
        blocks = [{'id': 1, 'start': 12, 'size': 12}, {'id': 2, 'start': 48, 'size': 24}]
        moved = pack(blocks)
        self.assertEqual(moved, 36)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 12)
        self.assertEqual(holes(blocks, 96), [(36, 60)])
        self.assertEqual(memory_stats(blocks, 96)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

