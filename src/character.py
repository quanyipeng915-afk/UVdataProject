import pygame
import cv2
import numpy as np

class Character:
    def __init__(self):
        # Initialize character properties
        self.width = 64  # pixel art size
        self.height = 64
        self.x = 400  # position on screen
        self.y = 300
        
        # Skin tone colors (from lighter to darker)
        self.skin_tones = [
            (255, 224, 189),  # Very light
            (255, 205, 148),  # Light
            (234, 192, 134),  # Medium light
            (225, 173, 114),  # Medium
            (198, 134, 66)    # Dark
        ]
        self.current_skin_tone = 0  # Index of current skin tone
        
        # Create a simple pixel art character (placeholder)
        self.create_character()
        
    def create_character(self):
        # Create a surface for the character
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        # This is where you would draw your pixel art character
        # For now, we'll just draw a simple shape
        pygame.draw.circle(self.image, self.skin_tones[self.current_skin_tone], 
                         (self.width//2, self.height//2), 20)
        
    def update(self, uv_index):
        # Update skin tone based on UV index
        # UV index typically ranges from 0-11+
        new_tone = min(int(uv_index / 2.5), len(self.skin_tones) - 1)
        if new_tone != self.current_skin_tone:
            self.current_skin_tone = new_tone
            self.create_character()  # Redraw character with new skin tone
            
    def draw(self, screen):
        # Draw the character on the screen
        screen.blit(self.image, (self.x - self.width//2, self.y - self.height//2))
