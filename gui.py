import pygame
from classes import Deck, Game

# constants for screen and card dimensions
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
CARD_WIDTH, CARD_HEIGHT = 80, 120

class BlackjackGUI:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Blackjack")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 24)

        # game state
        self.running = False
        self.deck = None
        self.game = None

    def new_shoe(self, num_decks: int = 1):
        # new show and game 
        self.deck = Deck(num_decks)
        self.game = Game(self.deck)

    def draw(self):
        # draw screen
        self.screen.fill((0, 128, 0))  # green felt

        if self.game:
            # dealer hand at top
            self.draw_hand(self.game.dealer.hand, (50, 50))
            # player hand at bottom
            self.draw_hand(self.game.player.hand, (50, 350))

        pygame.display.flip()

    def draw_hand(self, hand, start_pos):
        x, y = start_pos
        for card in hand:
            self.draw_card(card, x, y)
            x += CARD_WIDTH + 10

    def draw_card(self, card, x, y):
        rect = pygame.Rect(x, y, CARD_WIDTH, CARD_HEIGHT)
        pygame.draw.rect(self.screen, (255, 255, 255), rect)
        txt = self.font.render(str(card.value), True, (0, 0, 0))
        self.screen.blit(txt, (x + 10, y + 10))

    def game_loop(self):
        # main loop for the game 
        # start with a default single-deck shoe
        self.new_shoe(1)
        self.running = True

        # deal once so there is something to render
        try:
            self.game.deal_initial_cards()
        except Exception:
            pass

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    # placeholder for future hit/stand buttons
                    pass

            self.draw()
            self.clock.tick(30)


if __name__ == "__main__":
    gui = BlackjackGUI()
    gui.game_loop()
