import pygame

from models.game_model import GameModel
from settings import (FPS, HEIGHT, SAVE_FILE, STATE_GAME_OVER,
                      STATE_PLAYING, TITLE, WIDTH)
from storage import ScoreStorage
from views.game_view import GameView

JUMP_KEYS = (pygame.K_SPACE, pygame.K_UP)


class GameController:
    """Связывает клавиши, модель и отрисовку."""

    def __init__(self):
        pygame.init()
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)

        self._clock = pygame.time.Clock()
        self._storage = ScoreStorage(SAVE_FILE)
        self._model = GameModel(self._storage.load())
        self._view = GameView(screen)
        self._running = True

    def run(self):
        while self._running:
            self._handle_events()
            self._update()
            self._view.draw(self._model)
            self._clock.tick(FPS)
        pygame.quit()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._running = False
            elif event.type == pygame.KEYDOWN:
                self._handle_key(event.key)

    def _handle_key(self, key):
        if key == pygame.K_ESCAPE:
            self._running = False
            return

        state = self._model.state
        if state == STATE_PLAYING:
            if key in JUMP_KEYS:
                self._model.jump()
        elif key == pygame.K_SPACE:
            self._model.start()
        elif state == STATE_GAME_OVER and key == pygame.K_m:
            self._model.go_to_menu()

    def _update(self):
        previous_state = self._model.state
        self._model.update()

        # Игра только что закончилась: сохраняем рекорд
        if previous_state == STATE_PLAYING and self._model.state == STATE_GAME_OVER:
            self._storage.save(self._model.high_score)