import pygame
import math
from constants import *


class Bird:
    def __init__(self):
        self.x = SCREEN_WIDTH // 4
        self.y = SCREEN_HEIGHT // 2
        self.velocity = 0
        self.alive = True
        self.wing_angle = 0  # Угол для анимации крыльев
        self.wing_speed = 15  # Скорость махания крыльями
        self.wing_amplitude = 15  # Амплитуда движения крыльев
        self.time = 0  # Время для анимации

    def jump(self):
        self.velocity = JUMP_STRENGTH
        # При прыжке крылья сразу поднимаем вверх
        self.wing_angle = 0

    def update(self):
        # Увеличиваем время для анимации
        self.time += 1

        # Анимация крыльев - синусоидальное движение
        if self.alive:
            # Крылья машут быстрее, когда птица летит вверх
            flap_speed = self.wing_speed + abs(self.velocity) * 2
            self.wing_angle = math.sin(self.time / flap_speed) * self.wing_amplitude

        # Применяем гравитацию
        self.velocity += GRAVITY
        self.y += self.velocity

        # Проверка столкновения с полом и потолком
        if self.y >= SCREEN_HEIGHT - FLOOR_HEIGHT - BIRD_SIZE:
            self.y = SCREEN_HEIGHT - FLOOR_HEIGHT - BIRD_SIZE
            self.alive = False
            # При смерти крылья опускаются
            self.wing_angle = -30
        if self.y <= 0:
            self.y = 0
            self.velocity = 0

    def draw(self, screen):
        # Тело птички
        pygame.draw.circle(screen, YELLOW, (self.x, int(self.y)), BIRD_SIZE)

        # Крылья
        self.draw_wings(screen)

        # Глаз
        pygame.draw.circle(screen, BLACK, (self.x + 10, int(self.y) - 5), 8)
        pygame.draw.circle(screen, WHITE, (self.x + 12, int(self.y) - 7), 3)

        # Клюв
        pygame.draw.polygon(screen, RED, [
            (self.x + 15, int(self.y)),
            (self.x + 35, int(self.y)),
            (self.x + 15, int(self.y) + 10)
        ])

        # Хвостик (добавим для красоты)
        tail_y_offset = 5
        pygame.draw.polygon(screen, YELLOW, [
            (self.x - 25, int(self.y) - tail_y_offset),
            (self.x - 15, int(self.y)),
            (self.x - 25, int(self.y) + tail_y_offset)
        ])

    def draw_wings(self, screen):
        """Рисуем анимированные крылья"""
        # Цвет крыльев немного темнее тела
        wing_color = (200, 200, 0)

        # Левое крыло
        left_wing_points = [
            (self.x - 10, int(self.y)),  # Точка крепления к телу
            (self.x - 40, int(self.y) + self.wing_angle - 5),  # Кончик крыла
            (self.x - 20, int(self.y) + self.wing_angle + 10)  # Задняя часть крыла
        ]
        pygame.draw.polygon(screen, wing_color, left_wing_points)

        # Правое крыло (симметрично)
        right_wing_points = [
            (self.x + 10, int(self.y)),  # Точка крепления к телу
            (self.x + 40, int(self.y) + self.wing_angle - 5),  # Кончик крыла
            (self.x + 20, int(self.y) + self.wing_angle + 10)  # Задняя часть крыла
        ]
        pygame.draw.polygon(screen, wing_color, right_wing_points)

        # Контур крыльев для лучшей видимости
        pygame.draw.polygon(screen, BLACK, left_wing_points, 2)
        pygame.draw.polygon(screen, BLACK, right_wing_points, 2)

    def get_rect(self):
        # Немного уменьшаем hitbox для более справедливого геймплея
        rect_size = BIRD_SIZE * 1.5
        return pygame.Rect(self.x - rect_size / 2, self.y - rect_size / 2,
                           rect_size, rect_size)