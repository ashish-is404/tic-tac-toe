import pygame

pygame.init()

# Constants
WIDTH, HEIGHT = 700, 820
BOARD_SIZE = 540
BOARD_TOP = 170
BOARD_LEFT = (WIDTH - BOARD_SIZE) // 2
CELL = BOARD_SIZE // 3
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Colors
BG = (10, 18, 28)
NEON = (0, 205, 255)
ACCENT = (255, 0, 200)
ACCENT_O = (57, 255, 20)
CARD_BG = (12, 22, 34)
TEXT = (220, 230, 240)
SUB = (150, 170, 190)

# Fonts
TITLE = pygame.font.SysFont("Segoe UI", 20, bold=True)
NUM_F = pygame.font.SysFont("Segoe UI", 44, bold=True)
SMALL = pygame.font.SysFont("Segoe UI", 20)

def cell_rect(r, c):
    return pygame.Rect(BOARD_LEFT + c*CELL, BOARD_TOP + r*CELL, CELL, CELL)

def draw_score_cards(player_score, ai_score, draws):
    margin = 24
    card_w = (WIDTH - margin*4) // 3
    card_h = 86
    x = margin
    labels = [("Player X", ACCENT, player_score), ("Player O", ACCENT_O, ai_score), ("Draws", NEON, draws)]
    for (label, color, val) in labels:
        rect = pygame.Rect(x, 24, card_w, card_h)
        pygame.draw.rect(screen, CARD_BG, rect, border_radius=14)
        pygame.draw.rect(screen, NEON, rect, 3, border_radius=14)
        txt = TITLE.render(label, True, SUB)
        num = NUM_F.render(str(val), True, color)
        screen.blit(txt, (rect.x + 16, rect.y + 10))
        screen.blit(num, (rect.x + rect.w - num.get_width() - 16, rect.y + rect.h/2 - num.get_height()/2))
        x += card_w + margin

def draw_board_frame():
    board_rect = pygame.Rect(BOARD_LEFT, BOARD_TOP, BOARD_SIZE, BOARD_SIZE)
    pygame.draw.rect(screen, NEON, board_rect, 3, border_radius=10)

def draw_cells(board, hover_alpha):
    for r in range(3):
        for c in range(3):
            rect = cell_rect(r, c)
            inner = rect.inflate(-8, -8)
            pygame.draw.rect(screen, NEON if board[r][c]==" " else (6,10,20), inner, border_radius=6)
            pygame.draw.rect(screen, NEON, inner, 2, border_radius=6)

            # Draw X / O
            if board[r][c] == "X":
                start1 = (rect.x + 20, rect.y + 20)
                end1 = (rect.x + CELL - 20, rect.y + CELL - 20)
                start2 = (rect.x + 20, rect.y + CELL - 20)
                end2 = (rect.x + CELL - 20, rect.y + 20)
                pygame.draw.line(screen, ACCENT, start1, end1, 10)
                pygame.draw.line(screen, ACCENT, start2, end2, 10)
            elif board[r][c] == "O":
                center = (rect.x + CELL // 2, rect.y + CELL // 2)
                radius = CELL // 3
                pygame.draw.circle(screen, ACCENT_O, center, radius, 12)

def draw_bottom_area(board, player_turn):
    btn_w, btn_h = 160, 44
    btn_x = WIDTH//2 - btn_w//2
    btn_y = HEIGHT - 78
    btn_rect = pygame.Rect(btn_x, btn_y, btn_w, btn_h)
    mouse = pygame.mouse.get_pos()
    hovering = btn_rect.collidepoint(mouse)
    color = (255,120,40) if hovering else (20,20,26)
    pygame.draw.rect(screen, color, btn_rect, border_radius=12)
    pygame.draw.rect(screen, NEON, btn_rect, 2, border_radius=12)
    label = SMALL.render("Restart", True, TEXT)
    screen.blit(label, (btn_x + btn_w//2 - label.get_width()//2, btn_y + btn_h//2 - label.get_height()//2))
    return btn_rect

def draw_popup(message):
    w, h = 400, 160
    x = WIDTH//2 - w//2
    y = HEIGHT//2 - h//2
    rect = pygame.Rect(x, y, w, h)
    pygame.draw.rect(screen, CARD_BG, rect, border_radius=14)
    pygame.draw.rect(screen, NEON, rect, 3, border_radius=14)
    msg = pygame.font.SysFont("Segoe UI", 50, bold=True).render(message, True, TEXT)
    screen.blit(msg, (x + w//2 - msg.get_width()//2, y + h//2 - msg.get_height()//2))
