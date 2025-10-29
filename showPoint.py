from settingsGame import font, screen, white

def showPoints(point):
  value = font.render("Point: ", str(point), True, white)
  screen.blit(value, [10,10])