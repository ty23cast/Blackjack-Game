from classes import Deck, Game

# run game
while True:
    # configure a fresh shoe
    user_decks = int(input("How many decks would you like to play? -  "))
    shoe = Deck(user_decks)
    game = Game(shoe)

    # play hands until the player stops or the deck runs dry
    while True:
        if not game.play():                 
            break

    # ask if the user wants to start over with a new shoe
    cont = input("\nChange deck count and continue? (y/n): ").lower()
    if cont != "y":
        print("Thanks for playing!")
        break
