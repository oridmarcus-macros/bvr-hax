import pygame
import sys

pygame.init
pygame.font.init

font = pygame.font.SysFont("monospace", 36)

clock = pygame.time.Clock()

WIDTH, HEIGHT = 640, 640

ball = pygame.Rect((320,320), (10,10))

pongpaddle2 = pygame.Rect((550, 320), (40,160))

ballypos = ball.y

paddle_speed = 7
ball_dx = 5
ball_dy = 5

score_a = 0
score_b = 0

screen = pygame.display.set_mode((640,640))

running = True
while running:
    screen.fill((255,255,255))

    pong1ypos = pygame.mouse.get_pos()[1]

    pongpaddle = pygame.Rect((40, pong1ypos), (40,160))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and pongpaddle2.top > 0:
        pongpaddle2.y -= paddle_speed
    if keys[pygame.K_s] and pongpaddle2.bottom < HEIGHT:
        pongpaddle2.y += paddle_speed

    ball.x += ball_dx
    ball.y += ball_dy

    if ball.colliderect(pongpaddle) and ball_dx < 0:
        ball_dx *= -1


    if ball.colliderect(pongpaddle2) and ball_dx > 0:
        ball_dx *= -1

    pygame.draw.rect(screen,(0,0,0), ball)

    pygame.draw.rect(screen,(0,0,0), pongpaddle)

    pygame.draw.rect(screen,(0,0,0), pongpaddle2)

    score_text = font.render(f"{score_a}   {score_b}", True, (255, 255, 255))
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))

    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_dy *= -1

    if ball.left <= 0:
        score_b += 1
        ball.center = (WIDTH // 2, HEIGHT // 2)
        ball_dx *= -1  

    if ball.right >= WIDTH:
        score_a += 1
        ball.center = (WIDTH // 2, HEIGHT // 2) 
        ball_dx *= -1
   
    pygame.display.flip()
    clock.tick(60)

    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit
                running = False



pygame.quit()