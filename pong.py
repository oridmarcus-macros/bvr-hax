import pygame
import sys

pygame.init()
pygame.font.init()

font = pygame.font.SysFont("monospace", 50)
small_font = pygame.font.SysFont("monospace", 24)

clock = pygame.time.Clock()

WIDTH, HEIGHT = 640, 640

ball = pygame.Rect((320,320), (10,10))

pongpaddle2 = pygame.Rect((550, 320), (40,160))

ballypos = ball.y

WINNING_SCORE = 5
game_over = False
winner_text = ""

paddle_speed = 7
ball_dx = 5
ball_dy = 5

score_a = 0
score_b = 0

screen = pygame.display.set_mode((640,640))

running = True
while running:
    screen.fill((255,255,255))

    if not game_over:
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

        if score_a >= WINNING_SCORE:
            winner_text = "Player A Wins!"
            game_over = True
        elif score_b >= WINNING_SCORE:
            winner_text = "Player B Wins!"
            game_over = True

    

    pygame.draw.rect(screen,(0,0,0), ball)

    pygame.draw.rect(screen,(0,0,0), pongpaddle)

    pygame.draw.rect(screen,(0,0,0), pongpaddle2)

    score_text = font.render(f"{score_a}   {score_b}", True, (0, 0, 0))
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))

    if game_over:
        win_surface = font.render(winner_text, True, (0, 0, 0))
        restart_surface = small_font.render("Press SPACE to play again", True, (0, 0, 0))

        screen.blit(win_surface, (WIDTH // 2 - win_surface.get_width() // 2, HEIGHT // 2 - 40))
        screen.blit(restart_surface, (WIDTH // 2 - restart_surface.get_width() // 2, HEIGHT // 2 + 20))

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            score_a = 0
            score_b = 0
            ball.center = (WIDTH // 2, HEIGHT // 2)
            game_over = False

    
    pygame.display.flip()
    clock.tick(60)

    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit
                running = False



pygame.quit()