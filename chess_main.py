# file: chess_main.py
# author: Yug Patel
# last modified: 2/19/2026

"""
This is the main driver file, responsible for user input and current GameState object.
"""

import pygame as p
from chess_engine import GameState, Move

WIDTH = HEIGHT = 512
DIMENSION = 8
SQ_SIZE = HEIGHT // DIMENSION
MAX_FPS = 15  # for animation later on
IMAGES = {}  # dictionary with keys as piece names and values as png image files


def load_images():
    """
    Loading images is an expensive operation so this better happen only once.
    Initialize a global dictionary of images. This will be called exactly once in the main.
    """
    pieces = [
        "wR",
        "wN",
        "wB",
        "wQ",
        "wK",
        "wB",
        "wN",
        "wR",
        "wP",
        "bR",
        "bN",
        "bB",
        "bQ",
        "bK",
        "bB",
        "bN",
        "bR",
        "bP",
    ]
    for piece in pieces:
        IMAGES[piece] = p.transform.scale(
            p.image.load(f"images/{piece}.png"), (SQ_SIZE, SQ_SIZE)
        )


def main():
    """
    Main driver for the code. Handles user input and updating the graphics.
    """
    p.init()
    p.mixer.init()
    screen = p.display.set_mode((WIDTH, HEIGHT))  # set the window
    clock = p.time.Clock()
    screen.fill(p.Color("white"))

    gs = GameState()
    load_images()  # only call this once
    
    self_move_sound = p.mixer.Sound("sounds/move-self.wav")

    running = True
    sq_selected = () # no square selected initially, keep track of last user click, a tuple : (row, col)
    player_clicks = [] # keep track of player clicks. 2 tuples only, example: [(6,4), (4,4)]
    while running:
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            elif e.type == p.MOUSEBUTTONDOWN:
                location = p.mouse.get_pos()
                col = location[0] // SQ_SIZE
                row = location[1] // SQ_SIZE
                if sq_selected == (row, col): # if user clicked the same square twice
                    sq_selected = () # undo
                    player_clicks = [] # clear player clicks
                else:
                    sq_selected = (row, col)
                    player_clicks.append(sq_selected) # append for both first and second clicks
                # was this the user's 2nd click?
                if len(player_clicks) == 2:
                    move = Move(player_clicks[0], player_clicks[1], gs.board)
                    print(move.get_chess_notation())
                    gs.make_move(move)
                    self_move_sound.play()
                    sq_selected = () # reset user clicks
                    player_clicks = []
                    
        draw_game_state(screen, gs)
        clock.tick(MAX_FPS)
        p.display.flip()


def draw_game_state(screen, game_state):
    """
    Responsible for all graphics in current game state.
    """
    draw_board(screen)
    draw_pieces(screen, game_state.board)


def draw_board(screen):
    """
    Draw the squares on the board.
    Top Left square is always light colored from both black's and white's perspective.
    """
    colors = [p.Color("white"), p.Color("gray")]
    LIGHT_COLOR = p.Color("white")
    DARK_COLOR = p.Color("gray")
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            curr_color = LIGHT_COLOR if (r + c) % 2 == 0 else DARK_COLOR
            p.draw.rect(
                screen, curr_color, p.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE)
            )


def draw_pieces(screen, board):
    """
    Draw the pieces on the board using current GameState.board
    """
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = board[r][c]
            if piece != "--":
                # put the piece on the rectangle
                screen.blit(IMAGES[piece], p.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE))


if __name__ == "__main__":
    main()
