import pygame
import sys
from constants import *
from bird import Bird
from pipe import Pipe


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Flappy Bird")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 32)
        self.small_font = pygame.font.SysFont('Arial', 24)

        self.reset_game()

    def reset_game(self):
        self.bird = Bird()
        self.pipes = []
        self.score = 0
        self.last_pipe_time = pygame.time.get_ticks()
        self.game_over = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.game_over:
                        self.reset_game()
                    else:
                        self.bird.jump()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.game_over:
                    self.reset_game()
                else:
                    self.bird.jump()

    def spawn_pipe(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_pipe_time > PIPE_SPAWN_RATE:
            self.pipes.append(Pipe())
            self.last_pipe_time = current_time

    def update(self):
        if not self.game_over:
            self.bird.update()
            self.spawn_pipe()

            # Обновление труб
            for pipe in self.pipes[:]:
                pipe.update()

                # Удаление труб за экраном
                if pipe.x < -PIPE_WIDTH:
                    self.pipes.remove(pipe)

                # Проверка счета
                if not pipe.passed and pipe.x < self.bird.x:
                    pipe.passed = True
                    self.score += 1

                # Проверка столкновений
                if self.check_collision(pipe):
                    self.game_over = True
                    self.bird.alive = False

    def check_collision(self, pipe):
        bird_rect = self.bird.get_rect()
        top_pipe, bottom_pipe = pipe.get_rects()

        if bird_rect.colliderect(top_pipe) or bird_rect.colliderect(bottom_pipe):
            return True
        return False

    def draw_background(self):
        # Фон
        self.screen.fill(BLUE)

        # Рисуем пол
        pygame.draw.rect(self.screen, BROWN,
                         (0, SCREEN_HEIGHT - FLOOR_HEIGHT, SCREEN_WIDTH, FLOOR_HEIGHT))
        pygame.draw.rect(self.screen, DARK_GREEN,
                         (0, SCREEN_HEIGHT - FLOOR_HEIGHT, SCREEN_WIDTH, 20))

    def draw(self):
        # Рисуем фон
        self.draw_background()

        # Рисуем трубы
        for pipe in self.pipes:
            pipe.draw(self.screen)

        # Рисуем птичку
        self.bird.draw(self.screen)

        # Счет
        score_text = self.font.render(f'Очки: {self.score}', True, WHITE)
        self.screen.blit(score_text, (10, 10))

        # Экран окончания игры
        if self.game_over:
            self.draw_game_over()

        pygame.display.flip()

    def draw_game_over(self):
        game_over_text = self.font.render('Игра окончена!', True, RED)
        restart_text = self.small_font.render('Нажмите SPACE или кликните для рестарта', True, WHITE)

        self.screen.blit(game_over_text,
                         (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2,
                          SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(restart_text,
                         (SCREEN_WIDTH // 2 - restart_text.get_width() // 2,
                          SCREEN_HEIGHT // 2))

    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)