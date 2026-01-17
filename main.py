import sys
from game import Game

if __name__ == "__main__":
    # Check for debug flag
    debug = "--debug" in sys.argv or "-d" in sys.argv

    game = Game(debug=debug)
    game.run()
