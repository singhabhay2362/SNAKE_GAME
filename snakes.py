import pygame
import random
import sys
import os

# --------- Configuration ----------
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
CELL_SIZE = 20
FPS = 10

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
GRAY = (40, 40, 40)

GRID_WIDTH = WINDOW_WIDTH // CELL_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // CELL_SIZE

HIGHSCORE_FILE = "highscore.txt"


# --------- Helper functions ----------
def draw_grid(surface):
    for x in range(0, WINDOW_WIDTH, CELL_SIZE):
        pygame.draw.line(surface, GRAY, (x, 0), (x, WINDOW_HEIGHT))
    for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
        pygame.draw.line(surface, GRAY, (0, y), (WINDOW_WIDTH, y))


def random_food_position(snake):
    while True:
        pos = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if pos not in snake:
            return pos


def draw_rect(surface, pos, color):
    r = pygame.Rect(pos[0] * CELL_SIZE, pos[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(surface, color, r)


def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read().strip())
    return 0


def save_highscore(score):
    high = load_highscore()
    if score > high:
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(score))


# --------- Start Menu ----------
def show_start_menu(screen, font, big_font):
    while True:
        screen.fill(BLACK)
        title = big_font.render("SNAKE GAME", True, GREEN)
        rect = title.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 60))
        screen.blit(title, rect)

        start = font.render("Press ENTER to Start", True, WHITE)
        rect2 = start.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 10))
        screen.blit(start, rect2)

        quit_msg = font.render("Press ESC to Quit", True, WHITE)
        rect3 = quit_msg.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
        screen.blit(quit_msg, rect3)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


# --------- Main Game ----------
def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 36)
    big_font = pygame.font.SysFont(None, 72)

    show_start_menu(screen, font, big_font)

    high_score = load_highscore()

    # initial snake
    start_x = GRID_WIDTH // 2
    start_y = GRID_HEIGHT // 2
    snake = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]
    direction = (1, 0)
    next_direction = direction

    score = 0
    food = random_food_position(snake)
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_highscore(score)
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    save_highscore(score)
                    pygame.quit()
                    sys.exit()
                if not game_over:
                    if event.key in (pygame.K_LEFT, pygame.K_a) and direction != (1, 0):
                        next_direction = (-1, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-1, 0):
                        next_direction = (1, 0)
                    elif event.key in (pygame.K_UP, pygame.K_w) and direction != (0, 1):
                        next_direction = (0, -1)
                    elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -1):
                        next_direction = (0, 1)
                if game_over and event.key == pygame.K_r:
                    return main()

        if not game_over:
            direction = next_direction
            head_x, head_y = snake[0]
            dx, dy = direction
            new_head = (head_x + dx, head_y + dy)

            # wall collision
            if new_head[0] < 0 or new_head[0] >= GRID_WIDTH or new_head[1] < 0 or new_head[1] >= GRID_HEIGHT:
                game_over = True

            # self collision
            elif new_head in snake:
                game_over = True
            else:
                snake.insert(0, new_head)

                if new_head == food:
                    score += 10
                    food = random_food_position(snake)
                else:
                    snake.pop()

        # drawing
        screen.fill(BLACK)
        draw_grid(screen)

        draw_rect(screen, food, RED)

        for i, seg in enumerate(snake):
            color = GREEN if i == 0 else BLUE
            draw_rect(screen, seg, color)

        score_surf = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_surf, (10, 10))

        high_surf = font.render(f"High Score: {max(score, high_score)}", True, WHITE)
        screen.blit(high_surf, (10, 40))

        if game_over:
            save_highscore(score)
            over_surf = big_font.render("GAME OVER", True, RED)
            rect = over_surf.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30))
            screen.blit(over_surf, rect)
            instr_surf = font.render("Press R to Restart or ESC to Quit", True, WHITE)
            rect2 = instr_surf.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 30))
            screen.blit(instr_surf, rect2)

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
