import pygame

pygame.init()

screen = pygame.display.set_mode((640,640))

potato_img = pygame.image.load('/Users/orimarcus/bvr-hax/examplepygame/potato.jpeg')



running = True
x=0
clock = pygame.time.Clock()

font = pygame.font.Font(None, size=30)

while running:
    screen.fill((255,255,255))

    screen.blit(potato_img, (x, 30))

    hitbox = pygame.Rect(x, 30, potato_img.get_width(), potato_img.get_height())

    mpos = pygame.mouse.get_pos()

    target = pygame.Rect(300,0,160,280)
    collision = hitbox.colliderect(target)
    m_collison = target.collidepoint(mpos)
    pygame.draw.rect(screen, (255*collision, 255 * m_collison, 0), target)
    
    x += 1

    text = font.render('Hello World', True, (0,0,0))
    screen.blit(text, (300,100))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()

    clock.tick(60)

pygame.quit()