import pygame as pg

from ChessEngine import *

WIDTH = HEIGHT = 512

DIMENSION = 8

SQ_SIZE = HEIGHT // DIMENSION

MAX_FPS = 15
PIECES = ['bB', 'bK', 'bN', 'bp', 'bQ', 'bR', 'wB', 'wK', 'wN', 'wp', 'wQ', 'wR']
IMAGES = {}

def loadImages():
    for piece in PIECES:
        IMAGES[piece] = pg.transform.scale(pg.image.load(f"images/{piece}.bmp"), (SQ_SIZE, SQ_SIZE))
 

def main():
    pg.init()

    screen = pg.display.set_mode((HEIGHT, WIDTH), vsync=1)

    clock = pg.time.Clock()
    screen.fill(pg.Color('white'))
    gs = GameState()
    # print(gs.board)
    loadImages()
    running = True

    sqSelected = ()
    playerClicks = []

    while running:
        for e in pg.event.get():
            if e.type == pg.QUIT:
                running = False

            elif e.type == pg.MOUSEBUTTONDOWN:

                location = pg.mouse.get_pos()
                col = location[0] // SQ_SIZE
                row = location[1] // SQ_SIZE
                if sqSelected == (row, col):
                    sqSelected = ()
                    playerClicks = []
                sqSelected = (row, col)
                print(sqSelected)


        drawGameState(screen, gs)

        

        clock.tick(MAX_FPS)
        pg.display.flip()


def drawGameState(screen, gs):
    drawBoard(screen)
    drawPieces(screen, gs.board)


def drawBoard(screen):
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            if (r + c) % 2 == 0: color = pg.Color('#eeeed2')
            else: color = pg.Color('#769656')
            pg.draw.rect(screen, color, pg.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))



def drawPieces(screen, board):
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = board[r][c]

            if piece != "--":
                screen.blit(IMAGES[piece], pg.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))
            



if __name__ == "__main__" :
    main()

