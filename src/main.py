import pygame
import sys
from character import Character
from uv_data import UVData

# Initialize Pygame
pygame.init()

# Set up the display
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("UV Data Art")

# Initialize game objects
character = Character()
uv_data = UVData()

# Game loop
clock = pygame.time.Clock()
running = True

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update
    current_uv = uv_data.get_current_uv()
    character.update(current_uv)

    # Draw
    screen.fill((135, 206, 235))  # Sky blue background
    character.draw(screen)
    
    # Update display
    pygame.display.flip()
    clock.tick(60)  # 60 FPS

pygame.quit()
sys.exit()
