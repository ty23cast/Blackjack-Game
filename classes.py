import random

# card class
class Card:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return str(self.value)



# deck class
class Deck:
    def __init__(self, num_decks):
        # create a shoe containing *num_decks* of standard 52-card sets.
        # only the card values are tracked
        
        ranks = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]

        # build cards for each deck and each of the four suits
        self.cards = []
        for build_card in range(num_decks):
            for rank in ranks:
                for current_card in range(4):
                    self.cards.append(Card(rank))

        self.shuffle()

    def shuffle(self):
        random.shuffle(self.cards)

    def draw(self):
        # remove and return the top card raise if shoe is empty.
        if not self.cards:
            raise IndexError("no more cards in the deck")
        return self.cards.pop()

    @property
    def remaining(self):
        return len(self.cards)


# player class
class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []

    def add_card(self, card):
        self.hand.append(card)

    def get_score(self):
        values = [card.value for card in self.hand]
        score = sum(values)

        # adjust for aces (11 -> 1)
        while score > 21 and 11 in values:
            values[values.index(11)] = 1
            score = sum(values)

        return score

    def show_hand(self, reveal=True):
        if reveal:
            print(f"{self.name}'s hand: {self.hand} | Score: {self.get_score()}")
        else:
            print(f"{self.name}'s hand: [?, {self.hand[1]}]")


# game class
class Game:
    def __init__(self, deck: Deck):
        # supply a shared deck so that cards persist across hands
        self.deck = deck
        self.player = Player("Player")
        self.dealer = Player("Dealer")

    def reset_hands(self):
        self.player.hand = []
        self.dealer.hand = []

    def deal_initial_cards(self):
        for dealt_card in range(2):
            self.player.add_card(self.deck.draw())
            self.dealer.add_card(self.deck.draw())

    def player_turn(self):
        while True:
            self.player.show_hand()

            if self.player.get_score() > 21:
                self.dealer.show_hand()
                print("You busted! ")
                return
            else:
                self.dealer.show_hand(reveal=False)

            choice = input("Hit (h) or Stand (s)? ").lower()

            if choice == "h":
                self.player.add_card(self.deck.draw())
            elif choice == "s":
                break
            else:
                print("Invalid input.")

    def dealer_turn(self):
        while self.dealer.get_score() < 17:
            self.dealer.add_card(self.deck.draw())

    def determine_winner(self):
        player_score = self.player.get_score()
        dealer_score = self.dealer.get_score()

        print("\nFinal Hands:")
        self.player.show_hand()
        self.dealer.show_hand()

        if dealer_score > 21:
            print("Dealer busted! You win!\n ")
        elif player_score > dealer_score:
            print("You win!\n ")
        elif dealer_score > player_score:
            print("Dealer wins!\n ")
        else:
            print("It's a push! ")

    def play(self):
        deck_size = self.deck.remaining

        while self.deck.remaining > (0.2) * deck_size:
        # play hands while deck still has cards
            self.reset_hands()
            self.deal_initial_cards()
            self.player_turn()

            if self.player.get_score() <= 21:
                self.dealer_turn()
                self.determine_winner()
        
        # deck ran out mid-session caller should stop looping
        print("\nThe cut card has been reached!")
        return False


