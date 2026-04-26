import random
def comp_input():
    print("Computer picked: ")
    comp = random.choice(["ROCK","PAPER","SCISSORS"])
    print(comp)
    return comp