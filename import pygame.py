import pygame
pygame.init()

Width, Height = 800, 600
fps = 60

window = pygame.display.set_mode((Width, Height))
clock = pygame.time.Clock()

gunPX, gunPY = Width //2, Height - 30

play = True
while play:
    for ivent in pygame.event.get():
        if ivent.type == pygame.QUIT:
            play = False

    mousePX, mousePY = pygame.mouse.get_pos()
    b1, b2, b3 = pygame.mouse.get_pressed()

    gunPX += (mousePX - gunPX) * 0.1

    window.fill(pygame.color('black'))

    pygame.draw.circle(window, pygame.color('grey'), (gunPX, gunPY), 10)
    pygame.draw.line(window, pygame.color('grey'), (gunPX, gunPY), (gunPX, gunPY - 20), 5)

    pygame.display.update()
    clock.tick(fps)

pygame.quit