from Models.Game_object import GameObject
from Setting import (DINO_SIZE, DINO_X, FLOOR_Y, GRAVITY,
                      HITBOX_SHRINK, JUMP_FORCE)


class Dino(GameObject):
    def __init__(self):
        super().__init__(*DINO_SIZE)
        self._bottom = FLOOR_Y        
        self._velocity_y = 0
        self._on_ground = True
        self.reset()

    @property
    def on_ground(self):
        return self._on_ground

    @property
    def hitbox(self):
        return self.rect.inflate(*HITBOX_SHRINK)

    def reset(self):
        self.rect.centerx = DINO_X
        self._bottom = FLOOR_Y
        self.rect.bottom = FLOOR_Y
        self._velocity_y = 0
        self._on_ground = True

    def jump(self):
        if self._on_ground:
            self._velocity_y = JUMP_FORCE
            self._on_ground = False

    def update(self, speed=0):
        self._velocity_y += GRAVITY
        self._bottom += self._velocity_y

        if self._bottom >= FLOOR_Y:    
            self._bottom = FLOOR_Y
            self._velocity_y = 0
            self._on_ground = True

        self.rect.bottom = round(self._bottom)