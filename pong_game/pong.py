import pygame
import sys
import random

pygame.init()
pygame.font.init()

font = pygame.font.SysFont("monospace", 50)
small_font = pygame.font.SysFont("monospace", 24)

clock = pygame.time.Clock()

WIDTH, HEIGHT = 640, 640

ball = pygame.Rect((320,320), (10,10))

pongpaddle = pygame.Rect((40, 320), (40,160))
pongpaddle2 = pygame.Rect((550, 320), (40,160))


bounce_sfx = pygame.mixer.Sound("/Users/orimarcus/bvr-hax/pong_game/bounce.mp3")
score_sfx = pygame.mixer.Sound("/Users/orimarcus/bvr-hax/pong_game/yay.mp3")

ballypos = ball.y

WINNING_SCORE = 5
game_over = False
winner_text = ""

MAX_SPEED = 14

paddle_speed = 11
ball_dx = 5
ball_dy = 5

score_a = 0
score_b = 0

powerup = pygame.Rect(0, 0, 25, 25)
powerup_active = False
spawn_timer = 0
last_hit_by = None       
power_owner = None  
powerup_text = "Super Shot has spawned!"

color_a = (255, 220, 0) if power_owner == "A" else (0, 0, 0)
color_b = (255, 220, 0) if power_owner == "B" else (0, 0, 0)

screen = pygame.display.set_mode((640,640))

running = True
while running:
    screen.fill((255,255,255))

    if not game_over:
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] and pongpaddle.top > 0:
            pongpaddle.y -= paddle_speed
        if keys[pygame.K_s] and pongpaddle.bottom < HEIGHT:
            pongpaddle.y += paddle_speed
        if keys[pygame.K_UP] and pongpaddle2.top > 0:
            pongpaddle2.y -= paddle_speed
        if keys[pygame.K_DOWN] and pongpaddle2.bottom < HEIGHT:
            pongpaddle2.y += paddle_speed
        
        ball.x += ball_dx
        ball.y += ball_dy

        if ball.colliderect(pongpaddle) and ball_dx < 0:
            bounce_sfx.play()
            last_hit_by = "A"
            if power_owner == "A":
                ball_dx *= -1.6   
                ball_dy *= 1.3
                power_owner = None
            else:
                ball_dx *= -1.1
                ball_dy *= 1.1


        if ball.colliderect(pongpaddle2) and ball_dx > 0:
            bounce_sfx.play()
            last_hit_by = "B"
            if power_owner == "B":
               ball_dx *= -1.6
               ball_dy *= 1.3
               power_owner = None
            else: 
                ball_dx *= -1.1
                ball_dy *= 1.1

        if ball.top <= 0:
            bounce_sfx.play()
            ball.top = 0              
            ball_dy = abs(ball_dy)

        if ball.bottom >= HEIGHT:
            bounce_sfx.play()
            ball.bottom = HEIGHT      
            ball_dy = -abs(ball_dy)

        if ball.left <= 0:
            score_b += 1
            score_sfx.play()
            ball.center = (WIDTH // 2, HEIGHT // 2)
            ball_dx = 5
            ball_dy = 5

        if ball.right >= WIDTH:
            score_a += 1
            score_sfx.play()
            ball.center = (WIDTH // 2, HEIGHT // 2) 
            ball_dx = -5
            ball_dy = 5

        if score_a >= WINNING_SCORE:
            winner_text = "Player A Wins!"
            game_over = True
        elif score_b >= WINNING_SCORE:
            winner_text = "Player B Wins!"
            game_over = True

        ball_dx = max(-MAX_SPEED, min(MAX_SPEED, ball_dx))
        ball_dy = max(-MAX_SPEED, min(MAX_SPEED, ball_dy))

    if not powerup_active:
        spawn_timer += 1
    if spawn_timer >= 420:
        chosen_paddle = random.choice([pongpaddle, pongpaddle2])
        powerup.center = (chosen_paddle.centerx, random.randint(60, HEIGHT - 60))
        powerup_active = True
        spawn_timer = 0

    if powerup_active:
        pygame.draw.rect(screen, (255, 220, 0), powerup)
        powerup_surface = font.render(powerup_text, True, (255, 220, 0))

    if powerup_active:
        if pongpaddle.colliderect(powerup):
            power_owner = "A"
            powerup_active = False
        elif pongpaddle2.colliderect(powerup):
            power_owner = "B"
            powerup_active = False

    pygame.draw.rect(screen,(0,0,0), ball)

    pygame.draw.rect(screen, color_a, pongpaddle)
    pygame.draw.rect(screen, color_b, pongpaddle2)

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