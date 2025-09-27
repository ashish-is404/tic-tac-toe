import pygame
import sys
from ai import PLAYER, AI, best_move, get_winner, compute_win_line, is_draw
from ui import (
    screen, clock, FPS, CELL, BOARD_TOP, BOARD_LEFT, BOARD_SIZE,
    draw_score_cards, draw_board_frame, draw_cells,
    draw_bottom_area, draw_popup, cell_rect, BG, TITLE, SUB
)

# Game State
board = [[" "]*3 for _ in range(3)]
player_turn = True
game_over = False
winner = None
player_score = 0
ai_score = 0
draws = 0
hover_alpha = [[0]*3 for _ in range(3)]
HOVER_SPEED = 10
AI_DELAY_FRAMES = 18
ai_delay_counter = 0
win_line = None
win_anim_progress = 0.0
WIN_ANIM_SPEED = 0.02

# Reset Game 
def reset_board():
    global board, game_over, winner, win_line, win_anim_progress
    board = [[" "]*3 for _ in range(3)]
    game_over = False
    winner = None
    win_line = None
    win_anim_progress = 0.0

#  Main Loop 
def main():
    global player_turn, game_over, winner, player_score, ai_score, draws
    global ai_delay_counter, win_anim_progress, win_line

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        mx, my = pygame.mouse.get_pos()

        # Hover animation
        for r in range(3):
            for c in range(3):
                rect = cell_rect(r, c)
                if rect.collidepoint(mx, my) and board[r][c] == " ":
                    hover_alpha[r][c] = min(150, hover_alpha[r][c] + HOVER_SPEED)
                else:
                    hover_alpha[r][c] = max(0, hover_alpha[r][c] - HOVER_SPEED)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                btn = draw_bottom_area(board, player_turn)
                if btn.collidepoint(event.pos):
                    reset_board()
                    continue
                if game_over:
                    continue
                if BOARD_TOP <= my <= BOARD_TOP + BOARD_SIZE:
                    c = (mx - BOARD_LEFT) // CELL
                    r = (my - BOARD_TOP) // CELL
                    if 0 <= r < 3 and 0 <= c < 3 and board[r][c] == " " and player_turn:
                        board[r][c] = PLAYER
                        player_turn = False
                        ai_delay_counter = AI_DELAY_FRAMES

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset_board()

        # AI move with delay
        if not player_turn and not game_over:
            if ai_delay_counter > 0:
                ai_delay_counter -= 1
            else:
                mv = best_move(board)
                if mv:
                    board[mv[0]][mv[1]] = AI
                player_turn = True

        # Check winner/draw
        if not game_over:
            w = get_winner(board)
            if w is not None:
                winner = w
                win_line = compute_win_line(board)
                win_anim_progress = 0.0
                game_over = True
                if winner == PLAYER:
                    player_score += 1
                else:
                    ai_score += 1
            elif is_draw(board):
                game_over = True
                draws += 1

        # Winning line animation
        if win_line and win_anim_progress < 1.0:
            win_anim_progress = min(1.0, win_anim_progress + WIN_ANIM_SPEED)

        # Render everything
        screen.fill(BG)
        draw_score_cards(player_score, ai_score, draws)
        draw_board_frame()
        draw_cells(board, hover_alpha)
        if win_line:
            (ax, ay), (bx, by) = win_line
            px = ax + (bx - ax) * win_anim_progress
            py = ay + (by - ay) * win_anim_progress
            pygame.draw.line(screen, (255, 111, 0), (ax, ay), (px, py), 12)
        btn = draw_bottom_area(board, player_turn)

        # Popup on game over
        if game_over:
            if winner == PLAYER:
                draw_popup("YOU WIN")
            elif winner == AI:
                draw_popup("YOU LOSE")
            else:
                draw_popup("DRAW")

        mode_txt = TITLE.render("• Tic-Tac-Toe", True, SUB)
        screen.blit(mode_txt, (20, 120))
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
