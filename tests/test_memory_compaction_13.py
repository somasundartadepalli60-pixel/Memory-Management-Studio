import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_13(self):
        blocks = [{'id': 1, 'start': 13, 'size': 13}, {'id': 2, 'start': 52, 'size': 26}]
        moved = pack(blocks)
        self.assertEqual(moved, 39)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 13)
        self.assertEqual(holes(blocks, 104), [(39, 65)])
        self.assertEqual(memory_stats(blocks, 104)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

