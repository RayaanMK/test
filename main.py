import pygame

# 1. Initialize pygame
pygame.init()

# 2. Create a window (600x400 pixels)
screen = pygame.display.set_mode((600, 400))

# 3. Game loop (keeps window open)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:   # close button
            running = False

    # Fill background with black
    screen.fill((0, 0, 0))

    # Update the window
    pygame.display.flip()

pygame.quit()
