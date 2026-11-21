import pygame
import random

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
game_over = False
snake_x = 40
snake_y = 0
snake = [(0, 0), (20, 0), (40, 0)]
food_x = random.randrange(0, 1280, 20)
food_y = random.randrange(0, 720, 20)
speed = 20
direction = 0
changed_dir = False
past_dir = [0, 0]
game_over_dir = [["right", "up"], ["right", "down"], ["left", "up"], ["left", "down"], ["up", "left"], ["up", "right"], ["down", "left"], ["down", "right"]]
past_time = 0
eaten = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and game_over == True:
            if event.key == pygame.K_r:
                snake.clear()
                snake_x = 40
                snake_y = 0
                snake = [(0, 0), (20, 0), (40, 0)]
                food_x = random.randrange(0, 1280, 20)
                food_y = random.randrange(0, 720, 20)
                direction = 0
                game_over = False
                screen.fill("black")

    if game_over == False:
        if snake_x == food_x - 20 and snake_y == food_y and (direction == "right" or direction == 0):
            eaten = True
        elif snake_x == food_x + 20 and snake_y == food_y and direction == "left":
            eaten = True
        elif snake_y == food_y - 20 and snake_x == food_x and direction == "down":
            eaten = True
        elif snake_y == food_y + 20 and snake_x == food_x and direction == "up":
            eaten = True

        if eaten:
            food_x = random.randrange(0, 1280, 20)
            food_y = random.randrange(0, 720, 20)

        keys = pygame.key.get_pressed()
        arrowkeys = [keys[pygame.K_DOWN], keys[pygame.K_LEFT], keys[pygame.K_RIGHT], keys[pygame.K_UP]]
        if arrowkeys[2]:
            if past_dir[1] != "left":
                direction = "right"
                changed_dir = True
        elif arrowkeys[1]:
            if past_dir[1] != "right" and past_dir[1] != 0:
                direction = "left"
                changed_dir = True
        elif arrowkeys[0]:
            if past_dir[1] != "up":
                direction = "down"
                changed_dir = True
        elif arrowkeys[3]:
            if past_dir[1] != "down":
                direction = "up"
                changed_dir = True
        if changed_dir:
            past_dir.append(direction)
            past_dir.pop(0)

        if (pygame.time.get_ticks() - past_time) > 200:
            if direction == "right":
                snake_x += speed
            elif direction == "left":
                snake_x -= speed
            elif direction == "down":
                snake_y += speed
            elif direction == "up":
                snake_y -= speed
            elif direction == 0:
                snake_x += speed
            if eaten:
                snake.append((snake_x, snake_y))
                eaten = False
            else:
                snake.pop(0)
                snake.append((snake_x, snake_y))

            screen.fill("black")
            for i in range(len(snake)):
                x, y = snake[i]
                pygame.draw.rect(screen, (0, 255, 0), (x, y, 20, 20))
            pygame.draw.rect(screen, (255, 0, 0), (food_x, food_y, 20, 20))
            past_time = pygame.time.get_ticks()

        if (snake_x, snake_y) in snake[:-1]:
            game_over = True
            font = pygame.font.Font(None, 50)
            text = "GAME OVER"
            text_surface = font.render(text, True, (255, 255, 255))
            gameover_screen = text_surface.get_rect(center=(640, 320))
            screen.blit(text_surface, gameover_screen)
            pygame.display.flip()

        if snake_x < 0 or snake_x > 1280 or snake_y < 0 or snake_y > 720:
            game_over = True
            font = pygame.font.Font(None, 50)
            text = "GAME OVER"
            text_surface = font.render(text, True, (255, 255, 255))
            gameover_screen = text_surface.get_rect(center=(640, 320))
            screen.blit(text_surface, gameover_screen)
            pygame.display.flip()

    pygame.display.flip()
    clock.tick(60)


pygame.quit()