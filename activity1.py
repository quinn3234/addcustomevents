import pygame
import random
pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Custom Event + Collision Demo")

clock = pygame.time.Clock()

player_color = (255, 0, 0)   # red
enemy_color = (0, 0, 255)    # blue

player = pygame.Rect(100, 150, 60, 60)
enemy = pygame.Rect(350, 150, 60, 60)

def random_color():
    return (
        random.randint(50, 255),
        random.randint(50, 255),
        random.randint(50, 255)
    )

COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(COLOR_CHANGE_EVENT, 2000)   # every 2 seconds

running = True
game_over = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == COLOR_CHANGE_EVENT and not game_over:
            player_color = random_color()
            enemy_color = random_color()

    if not game_over:
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= 4
        if keys[pygame.K_RIGHT]:
            player.x += 4
        if keys[pygame.K_UP]:
            player.y -= 4
        if keys[pygame.K_DOWN]:
            player.y += 4

        if player.x < 0:
            player.x = 0
        if player.x + player.width > WIDTH:
            player.x = WIDTH - player.width
        if player.y < 0:
            player.y = 0
        if player.y + player.height > HEIGHT:
            player.y = HEIGHT - player.height

        if player.colliderect(enemy):
            game_over = True

    if not game_over:
        screen.fill((30, 30, 30))
        pygame.draw.rect(screen, player_color, player)
        pygame.draw.rect(screen, enemy_color, enemy)
    else:
        screen.fill((0, 0, 0))

        font = pygame.font.Font(None, 80)
        text = font.render("YOU LOSE", True, (255, 0, 0))  # retro red
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, text_rect)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
