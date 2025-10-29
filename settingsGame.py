import pygame

pygame.init()

width = 600
height = 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Game of snake')

white = (255,255,255)
green = (0,255,0)
black = (0,0,0)
red = (255,0,0)

clock = pygame.time.Clock()
speed = 15

blockSize = 20

font = pygame.font.SysFont(None, 35)