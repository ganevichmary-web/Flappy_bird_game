import pygame
import random
from constants import *


class Pipe:
    def __init__(self):
        self.x = SCREEN_WIDTH
        self.height = random.randint(100, SCREEN_HEIGHT - FLOOR_HEIGHT - PIPE_GAP - 100)
        self.passed = False

    def update(self):
        self.x -= PIPE_SPEED

    def draw(self, screen):
        # Верхняя труба
        pygame.draw.rect(screen, GREEN,
                         (self.x, 0, PIPE_WIDTH, self.height))
        pygame.draw.rect(screen, DARK_GREEN,
                         (self.x - 5, self.height - 20, PIPE_WIDTH + 10, 20))

        # Нижняя труба
        bottom_pipe_y = self.height + PIPE_GAP
        pygame.draw.rect(screen, GREEN,
                         (self.x, bottom_pipe_y, PIPE_WIDTH,
                          SCREEN_HEIGHT - bottom_pipe_y))
        pygame.draw.rect(screen, DARK_GREEN,
                         (self.x - 5, bottom_pipe_y, PIPE_WIDTH + 10, 20))

    def get_rects(self):
        top_rect = pygame.Rect(self.x, 0, PIPE_WIDTH, self.height)
        bottom_rect = pygame.Rect(self.x, self.height + PIPE_GAP,
                                  PIPE_WIDTH, SCREEN_HEIGHT)
        return top_rect, bottom_rect