# ================================================================
# MAIN SETTINGS & INITIALIZATION
# ================================================================

import pygame 
from FeaturesA import *
from FunctioningA import *
# ================================================================
#  FUNCTIONING PART (GAME LOGIC, CLASSES, AND MAIN LOOP)
# ================================================================
#As the name suggest
class Game :
    def __init__(self):
        self.screen = pygame.display.set_mode((Width,Height))
        pygame.display.set_caption(Title)
        self.clock = pygame.time.Clock()

    def run(self):
        self.play = True
        while self.play:
            self.clock.tick(FPS)
            self.events()
            self.draw()
        else:
            self.endgame()

    def new(self): 
        self.board = Board()
        self.board.display()

    def draw(self):
        self.screen.fill(BGcolour)
        self.board.draw(self.screen)
        pygame.display.flip()

    def restart_menu(self):
        restart = pygame.transform.scale(pygame.image.load(os.path.join("restart.png")), (310,70))
        win = pygame.transform.scale(pygame.image.load(os.path.join("win.png")), (Width,Width//4))
        lose = pygame.transform.scale(pygame.image.load(os.path.join("lose.png")), (Width,Width//4))
        one = True
        while one:
            if self.won():
                self.screen.blit(win,(0,Height//2-70))
            else:
                self.screen.blit(lose,(0,Height//2-70))
                
            self.screen.blit(restart, ((Width//2)-155,Height-70))
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit(0)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    px, py = pygame.mouse.get_pos()
                    if 0< px < Width//2:
                        game = Game()
                        game.new()
                        game.run()
                        break
                    else:
                        pygame.quit()
                        quit(0)

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit(0)
            if event.type == pygame.MOUSEBUTTONDOWN:
                px,py = pygame.mouse.get_pos()
                px //= Tile
                py //= Tile
                
                if 0 <= px < cols and 0 <= py < rows:
                    if event.button == 1:
                        if not self.board.board_list[px][py].flagged:
                            if not self.board.dig(px,py):
                                for row in self.board.board_list:
                                    for tile in row:
                                        if tile.flagged and tile.type !="M":
                                            tile.flagged = False
                                            tile.known = True
                                            tile.image = image_notABomb
                                        elif tile.type == "M":
                                            tile.known = True
                                self.play = False    
                    if event.button == 3:
                        if not self.board.board_list[px][py].known:
                            self.board.board_list[px][py].flagged = not self.board.board_list[px][py].flagged 
                    if self.won():
                        self.play = False
                        for row in self.board.board_list:
                            for tile in row:
                                if not tile.known:
                                    tile.flagged = True

    def won(self):
        for row in self.board.board_list:
            for tile in row:
                if tile.type != "M" and not tile.known:
                    return False
        return True

    def endgame(self):
        while True:
            self.restart_menu()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit(0)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    return
# ================================================================
# MAIN EXECUTION
# ================================================================

game = Game()
game.new()
game.run()
