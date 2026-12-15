import pygame
import sys

pygame.init()

screen = pygame.display.set_mode((640,640))
clock = pygame.time.Clock()

big_code = [pygame.K_b, pygame.K_i, pygame.K_g]
small_code = [pygame.K_t, pygame.K_i,pygame.K_n,pygame.K_y]
fast_code = [pygame.K_o, pygame.K_o, pygame.K_o,pygame.K_o]
key_history = []

player_speed = 8

player = pygame.Rect(320,320,60,60)

def check_combos():
    if key_history[-len(big_code):] == big_code:
        player.inflate_ip(40,40)
        key_history.clear()
    if key_history[-len(small_code):] == small_code:
        player.inflate_ip(-40,-40)
        key_history.clear()
    if key_history[-len(fast_code):] == fast_code:
            player_speed +1
            key_history.clear()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            key_history.append(event.key)
            if len(key_history) > 10:
                key_history.pop(0)
        
        check_combos()

    screen.fill((255,255,255))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player.top > 0:
        player.y -= player_speed
    if keys[pygame.K_s] and player.bottom < 640:
        player.y += player_speed
    if keys[pygame.K_a] and player.left > 0:
        player.x -= player_speed
    if keys[pygame.K_d] and player.right < 640:
        player.x += player_speed

    pygame.draw.rect(screen, 'black', player)
    pygame.display.flip()
    clock.tick(30)