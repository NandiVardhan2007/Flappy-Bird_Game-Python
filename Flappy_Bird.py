import pygame
import random
import sys

# Initialize
pygame.init()
WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - Realistic VFX")
clock = pygame.time.Clock()
FPS = 60

# Colors
WHITE = (255, 255, 255)
SKY = (135, 206, 235)
PIPE_COLOR = (34, 139, 34)

# Bird settings
bird_img = pygame.image.load("Flappy_Bird.png")  # Bird image (transparent)
bird_img = pygame.transform.scale(bird_img, (100, 100))
bird_x, bird_y = 50, HEIGHT // 2
bird_vel = 0
gravity = 0.5
flap_strength = -7

# Background
bg_img = pygame.image.load("Background.png")  # Sky background
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

# Pipes
pipe_width = 80
pipe_gap = 400
pipes = []
pipe_speed =10

# Score
font = pygame.font.SysFont('Arial', 36)
score = 0

def draw_bird(x, y):
    screen.blit(bird_img, (x, y))

def create_pipe():
    top_height = random.randint(100, HEIGHT - pipe_gap - 100)
    bottom_height = HEIGHT - top_height - pipe_gap
    top_rect = pygame.Rect(WIDTH, 0, pipe_width, top_height)
    bottom_rect = pygame.Rect(WIDTH, top_height + pipe_gap, pipe_width, bottom_height)
    return {"top": top_rect, "bottom": bottom_rect, "scored": False}

def move_pipes(pipes):
    for pipe in pipes:
        pipe["top"].x -= pipe_speed
        pipe["bottom"].x -= pipe_speed
    return [pipe for pipe in pipes if pipe["top"].x + pipe_width > 0]

def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, PIPE_COLOR, pipe["top"])
        pygame.draw.rect(screen, PIPE_COLOR, pipe["bottom"])

def check_collision(bird_rect, pipes):
    for pipe in pipes:
        if bird_rect.colliderect(pipe["top"]) or bird_rect.colliderect(pipe["bottom"]):
            return True
    return bird_rect.top < 0 or bird_rect.bottom > HEIGHT

def draw_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (20, 20))

# Main game loop
running = True
while running:
    clock.tick(FPS)
    screen.blit(bg_img, (0, 0))

    # Input
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]:
        bird_vel = flap_strength

    bird_vel += gravity
    bird_y += bird_vel

    # Create pipes
    if not pipes or pipes[-1]["top"].x < WIDTH - 250:
        pipes.append(create_pipe())

    # Move and draw
    pipes = move_pipes(pipes)
    draw_pipes(pipes)
    draw_bird(bird_x, bird_y)

    # Collision
    bird_rect = pygame.Rect(bird_x, bird_y, 50, 50)
    if check_collision(bird_rect, pipes):
        pygame.time.delay(1000)
        bird_y = HEIGHT // 2
        bird_vel = 0
        pipes = []
        score = 0

    # Score logic
    for pipe in pipes:
        if pipe["top"].x + pipe_width < bird_x and not pipe["scored"]:
            score += 1
            pipe["scored"] = True

    draw_score(score)
    pygame.display.update()

pygame.quit()
sys.exit()