import pygame
import random

class Paddle:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = 7
        self.reaction_counter = 0


    def move(self, dy, screen_height):
        self.y += dy
        self.y = max(0, min(self.y, screen_height - self.height))

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def auto_track(self, ball, screen_height):
        self.reaction_counter += 1
        if self.reaction_counter % 3 != 0:  # reacts only 1 in 4 frames
            return

        ai_speed = 8
        target_y = ball.y + ball.height / 2
        center_y = self.y + self.height / 2

        if target_y < center_y - 10:
            self.move(-ai_speed, screen_height)
        elif target_y > center_y + 10:
            self.move(ai_speed, screen_height)


