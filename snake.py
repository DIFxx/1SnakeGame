import pygame
import random
import sys

# инициализация Pygame
pygame.init()

# Константы
WIDTH, HEIGHT = 600, 600
GRID_SIZE = 20
FPS = 10

# Цвета (R, G, B)
BLACK = (0,0,0)
WHITE = (255,255,255)
GREEN = (0,150,0)
RED = (255,0,0)
BLUE = (0,0,255)

# Создание окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Змейка')
clock = pygame.time.Clock()

ingame = True
while ingame:
    Clock.tick(FPS)
    # Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Выход из игры
            pygame.time.delay(500)
            pygame.quit()
            sys.exit()

    # Рендеринг
    screen.fill(GREEN)

    # Обновление экрана
    pygame.display.update()

