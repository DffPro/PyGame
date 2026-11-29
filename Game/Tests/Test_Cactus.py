import unittest

from Models.Cactus import Cactus
from Models.Game_Model import GameModel
from Setting import (SPEED_UP_EVERY, START_SPEED, STATE_GAME_OVER,
                      STATE_MENU, STATE_PLAYING, WIDTH)


def pass_cactus(model):
    """Добавляет кактус за правым краем и обновляет игру."""
    cactus = Cactus(80)
    cactus.rect.left = WIDTH + 1
    model.add_cactus(cactus)
    model.update()


class TestCactus(unittest.TestCase):
    def test_cactus_moves_right(self):
        cactus = Cactus(80)
        x = cactus.rect.x
        cactus.update(5)
        self.assertEqual(cactus.rect.x, x + 5)

    def test_cactus_off_screen(self):
        cactus = Cactus(80)
        self.assertFalse(cactus.is_off_screen())
        cactus.rect.left = WIDTH + 1
        self.assertTrue(cactus.is_off_screen())


class TestGameModel(unittest.TestCase):
    def setUp(self):
        self.model = GameModel()

    def test_starts_in_menu(self):
        self.assertEqual(self.model.state, STATE_MENU)

    def test_start_begins_game(self):
        self.model.start()
        self.assertEqual(self.model.state, STATE_PLAYING)
        self.assertEqual(self.model.score, 0)

    def test_score_grows_when_cactus_passed(self):
        self.model.start()
        pass_cactus(self.model)
        self.assertEqual(self.model.score, 1)

    def test_speed_grows_with_score(self):
        self.model.start()
        for _ in range(SPEED_UP_EVERY):
            pass_cactus(self.model)
        self.assertEqual(self.model.speed, START_SPEED + 1)

    def test_collision_ends_game_and_saves_record(self):
        self.model.start()
        pass_cactus(self.model)
        pass_cactus(self.model)

        cactus = Cactus(80)
        cactus.rect.center = self.model.dino.rect.center
        self.model.add_cactus(cactus)
        self.model.update()

        self.assertEqual(self.model.state, STATE_GAME_OVER)
        self.assertEqual(self.model.high_score, 2)

    def test_nothing_happens_in_menu(self):
        self.model.update()
        self.assertEqual(self.model.score, 0)


if __name__ == '__main__':
    unittest.main()