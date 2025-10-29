import random
import time

from settingsGame import width, height, blockSize, pygame, screen, white, red, green, clock, speed
from showPoint import showPoints

def game():
  x = width // 2
  y = height // 2
  x_change = 0
  y_change = 0

  snake = []
  snakeSize = 1

  food_x = round(random.randrange(0, width - blockSize) / 20) * 20
  food_y = round(random.randrange(0, height - blockSize) / 20) * 20

  endTheGame = False

  while not endTheGame:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        endTheGame = True
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_LEFT:
          x_change = -blockSize
          y_change = 0
        elif event.key == pygame.K_RIGHT:
          x_change = blockSize
          y_change = 0
        elif event.key == pygame.K_UP:
          y_change = -blockSize
          x_change = 0
        elif event.key == pygame.K_DOWN:
          y_change = blockSize
          x_change = 0

    
    x += x_change
    y += y_change

    if x >= width or x < 0 or y >= height or y < 0:
      endTheGame = True

    screen.fill(white)

    pygame.draw.rect(screen, red, [food_x, food_y, blockSize, blockSize])

    head = []
    head.append(x)
    head.append(y)
    snake.append(head)

    if len(snake) > snakeSize:
      del snake[0]

    for block in snake[:-1]:
      if block == head:
        endTheGame = True

    for block in snake:
      pygame.draw.rect(screen, green, [block[0], block[1], blockSize, blockSize])

    showPoints(snakeSize - 1)

    pygame.display.update()

    if x == food_x and y == food_y:
      food_x = round(random.randrange(0, width - blockSize) / 20) * 20
      food_y = round(random.randrange(0, height - blockSize) / 20) * 20
      snakeSize += 1

    clock.tick(speed)

  screen.fill(white)

  text = f"Game Over, Points: {snakeSize - 1}"
  font = pygame.font.SysFont(None, 48)  
  surf = font.render(text, True, red)   
  rect = surf.get_rect(center=(width // 2, height // 3))

  screen.blit(surf, rect)
  pygame.display.update()  

  time.sleep(3)
  pygame.quit()

