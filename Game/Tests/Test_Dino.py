import unittest

from Models.Dino import Dino
from Setting import FLOOR_Y


class TestDino(unittest.TestCase):
    def setUp(self):
        self.dino = Dino()

    def test_starts_on_ground(self):
        self.assertTrue(self.dino.on_ground)
        self.assertEqual(self.dino.rect.bottom, FLOOR_Y)

    def test_jump_leaves_ground(self):
        self.dino.jump()
        self.dino.update()
        self.assertFalse(self.dino.on_ground)
        self.assertLess(self.dino.rect.bottom, FLOOR_Y)

    def test_dino_lands_after_jump(self):
        self.dino.jump()
        for _ in range(100):
            self.dino.update()
        self.assertTrue(self.dino.on_ground)
        self.assertEqual(self.dino.rect.bottom, FLOOR_Y)

    def test_no_double_jump(self):
        other = Dino()
        self.dino.jump()
        other.jump()
        for _ in range(10):
            self.dino.update()
            other.update()
        self.dino.jump()               # второй прыжок в воздухе
        self.dino.update()
        other.update()
        self.assertEqual(self.dino.rect.bottom, other.rect.bottom)

    def test_reset(self):
        self.dino.jump()
        self.dino.update()
        self.dino.reset()
        self.assertTrue(self.dino.on_ground)
        self.assertEqual(self.dino.rect.bottom, FLOOR_Y)


if __name__ == '__main__':
    unittest.main()