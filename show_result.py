from user import user_input
from computer import comp_input

def check_winner(player, computer):
    player = player.upper()
    computer = computer.upper()

    if player == '1':
        player = 'ROCK'
    elif player == '2':
        player = 'PAPER'
    elif player == '3':
        player = 'SCISSORS'

    if player == computer:
        print("Nice try! It's a draw.")
    elif (player == 'ROCK' and computer == 'SCISSORS') or \
         (player == 'PAPER' and computer == 'ROCK') or \
         (player == 'SCISSORS' and computer == 'PAPER'):
        print("You win!!!\n")
        print("Well played champion.😎")
    else:
        print("Computer wins!!!.\n")
        print("Better luck next time.😔")