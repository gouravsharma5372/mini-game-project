def user_input():
    print("Choose one:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    opt = ['ROCK','PAPER','SCISSORS','1','2','3']
    while True:
        user = input("Your choice: ").strip().upper()
        if user in opt:
            return user
        print("Enter valid choice!!!")