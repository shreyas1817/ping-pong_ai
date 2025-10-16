import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def move(self, player_paddle=None, ai_paddle=None):
        # Predict next position
        next_x = self.x + self.velocity_x
        next_y = self.y + self.velocity_y
        ball_rect = pygame.Rect(next_x, next_y, self.width, self.height)

        # Paddle collisions first
        if player_paddle and ball_rect.colliderect(player_paddle.rect()):
            self.velocity_x *= -1
            next_x = player_paddle.x + player_paddle.width  # prevent sticking
            if hasattr(self, "sound_paddle"):
                self.sound_paddle.play()

        if ai_paddle and ball_rect.colliderect(ai_paddle.rect()):
            self.velocity_x *= -1
            next_x = ai_paddle.x - self.width
            if hasattr(self, "sound_paddle"):
                self.sound_paddle.play()

        # Wall collisions
        if next_y <= 0:
            self.velocity_y *= -1
            next_y = 0
            if hasattr(self, "sound_wall"):
                self.sound_wall.play()
        elif next_y + self.height >= self.screen_height:
            self.velocity_y *= -1
            next_y = self.screen_height - self.height
            if hasattr(self, "sound_wall"):
                self.sound_wall.play()

        # Apply the position update
        self.x = next_x
        self.y = next_y

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
