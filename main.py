import pygame
import random

HEIGTH = 1000
WIDTH = 1000

numbers: list = list(range(1, HEIGTH))
random.shuffle(numbers)
length = len(numbers) - 1

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGTH))
clock = pygame.time.Clock()

colores = [(int((i / HEIGTH)*255), 125, 125)
           for i in range(HEIGTH)]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("purple")

    # Bubble short
    for i in range(length):
        if numbers[i] > numbers[i+1]:
            num = numbers[i]
            numbers[i] = numbers[i+1]
            numbers[i+1] = num

    # draw list
    for num, i in enumerate(numbers):
        pygame.draw.rect(screen, colores[num],
                         pygame.Rect(i, HEIGTH-num, 1, num))

    length -= 1

    # repeat
    if length < 0:
        random.shuffle(numbers)
        length = len(numbers) - 1
        pygame.time.delay(1000)

    pygame.display.flip()

    clock.tick()

pygame.quit()
