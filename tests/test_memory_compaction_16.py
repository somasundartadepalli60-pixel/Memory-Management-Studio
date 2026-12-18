import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_16(self):
        blocks = [{'id': 1, 'start': 16, 'size': 16}, {'id': 2, 'start': 64, 'size': 32}]
        moved = pack(blocks)
        self.assertEqual(moved, 48)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 16)
        self.assertEqual(holes(blocks, 128), [(48, 80)])
        self.assertEqual(memory_stats(blocks, 128)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

