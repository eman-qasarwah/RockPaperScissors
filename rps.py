import random

moves = ['rock', 'paper', 'scissors']


class Player:
    def __init__(self):
        self.my_move = 'rock'
        self.their_move = 'rock'

    def learn(self, my_move, their_move):
        self.my_move = my_move
        self.their_move = their_move


class RockPlayer(Player):
    def __init__(self):
        super().__init__()

    def move(self):
        return 'rock'

    def learn(self, my_move, their_move):
        self.my_move = my_move
        self.their_move = their_move


class RandomPlayer(Player):
    def __init__(self):
        super().__init__()

    def move(self):
        return random.choice(moves)

    def learn(self, my_move, their_move):
        self.my_move = my_move
        self.their_move = their_move


class ReflectPlayer(Player):
    def __init__(self):
        super().__init__()
        self.round = False

    def move(self):
        if not self.round:
            self.round = True
            return random.choice(moves)
        else:
            return self.their_move

    def learn(self, my_move, their_move):
        self.my_move = my_move
        self.their_move = their_move


class CyclePlayer(Player):
    def __init__(self):
        super().__init__()
        self.counter = 0

    def move(self):
        if self.counter == 0:
            self.counter += 1
            return 'rock'
        elif self.counter == 1:
            self.counter += 1
            return 'paper'
        else:
            self.counter = 0
            return 'scissors'

    def learn(self, my_move, their_move):
        self.my_move = my_move
        self.their_move = their_move


class HumanPlayer(Player):
    def __init__(self):
        super().__init__()

    def move(self):
        while True:
            ans = input("please enter your move ").lower()
            if ans in moves:
                break
            else:
                print("Invalid input, try again.")
        return ans

    def learn(self, my_move, their_move):
        self.my_move = my_move
        self.their_move = their_move


def beats(one, two):
    if ((one == 'rock' and two == 'scissors') or
            (one == 'scissors' and two == 'paper') or
            (one == 'paper' and two == 'rock')):
        print("Player one beats player two in this round")
        return 1

    if ((two == 'rock' and one == 'scissors') or
            (two == 'scissors' and one == 'paper') or
            (two == 'paper' and one == 'rock')):
        print("Player two beats player one in this round")
        return 2
    else:
        return 0


class Game:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
        self.score1 = 0
        self.score2 = 0
        self.roundgame = 0

    def play_round(self):
        move1 = self.p1.move()
        move2 = self.p2.move()
        print(f"Player 1: {move1}  Player 2: {move2}")
        winner = beats(move1, move2)

        if (winner == 1):
            self.score1 += 1
        elif (winner == 2):
            self.score2 += 1
        else:
            print(f"no winner in round {self.roundgame + 1}")

        self.p1.learn(move1, move2)
        self.p2.learn(move2, move1)
        self.roundgame += 1

    def play_game(self):
        print("Game start!")
        for round in range(3):
            print(f"Round {round + 1}:")
            self.play_round()

        if (self.score1 > self.score2):
            print("the winner is player one")
        elif (self.score1 < self.score2):
            print("the winner is player two")
        else:
            print("no winner")

        ans = input("Game over!,would you like to play again ? "
                    "(yes,no)")
        if (ans.lower() == "yes"):
            self.play_game()
        else:
            print("thank you")


if __name__ == '__main__':
    game = Game(HumanPlayer(), RandomPlayer())
    game.play_game()
