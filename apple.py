# apple.py

import pygame
import random
from settings import RED, BLOCK_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT

class Apple:
    def __init__(self):
        self.reposition()

    def reposition(self):
        self.x = random.randint(0, (SCREEN_WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        self.y = random.randint(0, (SCREEN_HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE

    def draw(self, surface):
        pygame.draw.rect(surface, RED, (self.x, self.y, BLOCK_SIZE, BLOCK_SIZE))

    def position(self):
        return (self.x, self.y)
