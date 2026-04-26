import msvcrt
from user import user_input
from computer import comp_input
from show_result import check_winner

def mini_game():
    while True:
        print("Ready to play?\n")
        print("Press Esc if you want to exit the game.")
        print("Or")
        print("Press any key to continue -> ")
        key = msvcrt.getch()
        if key == b'\x1b':
            print('See you later.👋')  
            print("Take care.👋")
            break            
        user = user_input()
        print("\n")
        comp = comp_input()
        print("\n")
        check_winner(user, comp)
        print("\n")
        

mini_game()