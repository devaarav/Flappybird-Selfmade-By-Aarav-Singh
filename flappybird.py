import pygame
import random
import sys

pygame.init()

WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()


bird_x = 50
bird_y = HEIGHT // 2
bird_radius = 15
bird_vel = 0
gravity = 0.5
jump_power = -8


pipe_width = 70
pipe_gap = 150
pipe_speed = 3

pipes = []

def create_pipe():
    height = random.randint(100, 400)
    top_rect = pygame.Rect(WIDTH, 0, pipe_width, height)
    bottom_rect = pygame.Rect(WIDTH, height + pipe_gap, pipe_width, HEIGHT)
    return top_rect, bottom_rect

pipes.append(create_pipe())

score = 0
font = pygame.font.SysFont("Arial", 30)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_vel = jump_power

    
    bird_vel += gravity
    bird_y += bird_vel

    
    for pipe in pipes:
        pipe[0].x -= pipe_speed
        pipe[1].x -= pipe_speed


    if pipes[-1][0].x < WIDTH - 200:
        pipes.append(create_pipe())

   
    if pipes[0][0].x < -pipe_width:
        pipes.pop(0)
        score += 1

   
    for pipe in pipes:
        if pygame.Rect(bird_x - bird_radius, bird_y - bird_radius, bird_radius * 2, bird_radius * 2).colliderect(pipe[0]) or \
           pygame.Rect(bird_x - bird_radius, bird_y - bird_radius, bird_radius * 2, bird_radius * 2).colliderect(pipe[1]):
            pygame.quit()
            sys.exit()

    
    if bird_y <= 0 or bird_y >= HEIGHT:
        pygame.quit()
        sys.exit()

    
    screen.fill((135, 206, 250))  # sky blue

    # Draw pipes
    for pipe in pipes:
        pygame.draw.rect(screen, (0, 200, 0), pipe[0])
        pygame.draw.rect(screen, (0, 200, 0), pipe[1])

    # Draw bird
    pygame.draw.circle(screen, (255, 255, 0), (bird_x, int(bird_y)), bird_radius)

    # Draw score
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)
