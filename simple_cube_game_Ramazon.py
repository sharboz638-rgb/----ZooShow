import pygame, random
pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
player = pygame.Rect(50, 50, 30, 30)
red = pygame.Rect(500, 300, 30, 30)
food = pygame.Rect(250, 180, 20, 20)
try:
    pygame.mixer.init()
    sound = pygame.mixer.Sound("sharingan.wav")
except:
    sound = None
score = 0
font = pygame.font.SysFont(None, 30)
started = False
run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: run = False
        if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
            started = True
    k = pygame.key.get_pressed()
    if started:
        if k[pygame.K_LEFT]: player.x -= 5
        if k[pygame.K_RIGHT]: player.x += 5
        if k[pygame.K_UP]: player.y -= 5
        if k[pygame.K_DOWN]: player.y += 5
        player.clamp_ip(screen.get_rect())
        red.x += (player.x > red.x) * 2 - (player.x < red.x) * 2
        red.y += (player.y > red.y) * 2 - (player.y < red.y) * 2
        if player.colliderect(food):
            score += 1
            food.topleft = (random.randint(0, 580), random.randint(0, 380))
        if player.colliderect(red):
            if sound: sound.play()
            player.topleft, red.topleft = (50, 50), (500, 300)
            score, started = 0, False
    screen.fill("white")
    pygame.draw.rect(screen, "blue", player)
    pygame.draw.rect(screen, "red", red)
    pygame.draw.rect(screen, "green", food)
    screen.blit(font.render("Score: " + str(score), True, "black"), (10, 10))
    if not started:
        screen.blit(font.render("Press SPACE to start", True, "black"), (200, 350))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
