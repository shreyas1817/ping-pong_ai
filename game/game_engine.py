import pygame
from .paddle import Paddle
from .ball import Ball

# Initialize sound mixer
pygame.mixer.init()

# Game Engine

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        self.winning_score = 5  # default
        # Load sound effects
        self.sound_paddle = pygame.mixer.Sound("assets/sounds/paddle_hit.wav")
        self.sound_wall = pygame.mixer.Sound("assets/sounds/wall_bounce.wav")
        self.sound_score = pygame.mixer.Sound("assets/sounds/score.wav")


        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        # Assign sound effects to the ball
        self.ball.sound_wall = self.sound_wall
        self.ball.sound_paddle = self.sound_paddle


        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        self.ball.move(self.player, self.ai)

        if self.ball.x <= 0:
            self.ai_score += 1
            self.sound_score.play()
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.sound_score.play()
            self.ball.reset()

        self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Draw score
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))

    def check_game_over(self, screen):
        winner_text = None
        if self.player_score >= self.winning_score:
            winner_text = "Player Wins!"
        elif self.ai_score >= self.winning_score:
            winner_text = "AI Wins!"

        if winner_text:
            # Show winner message
            font_large = pygame.font.SysFont("Arial", 50)
            text_surface = font_large.render(winner_text, True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 2))
            screen.blit(text_surface, text_rect)
            pygame.display.flip()
            pygame.time.delay(1500)

            # Display replay menu
            self.show_replay_menu(screen)

    def show_replay_menu(self, screen):
        font_title = pygame.font.SysFont("Arial", 40)
        font_option = pygame.font.SysFont("Arial", 30)

        title_surface = font_title.render("Play Again?", True, (255, 255, 255))
        options = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Exit"
        ]

        # Display the replay menu
        screen.fill((0, 0, 0))
        screen.blit(title_surface, title_surface.get_rect(center=(self.width // 2, self.height // 3)))

        for i, option in enumerate(options):
            text_surface = font_option.render(option, True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 2 + i * 40))
            screen.blit(text_surface, text_rect)

        pygame.display.flip()

        # Wait for user input
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        self.winning_score = 3
                        waiting = False
                    elif event.key == pygame.K_5:
                        self.winning_score = 5
                        waiting = False
                    elif event.key == pygame.K_7:
                        self.winning_score = 7
                        waiting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()

            pygame.time.delay(100)

        # Reset game state for a new match
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
