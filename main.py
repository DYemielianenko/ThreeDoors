import random
yesno = "-1"
doors = [0,0,0]
index = [0,1,2]

# Привітання, ім'я, правила
name = input(f"Hello and welcome to the Three Doors game! \nTo continue, enter your name: ")
print("="*80)
print(f"Nice to meet you, {name}! \nDo you know the rules?")
while yesno != "yes" and yesno != "no":
    yesno = input(f"Answer 1 for 'yes' or 0 for 'no': ")
if yesno == "no":
    print("You will be presented with 3 options to pick 1."
          "\nAfter that the computer will tell you which of the remaining 2 options does not contain 'a prize'."
          "\nNext, you have a choice to change your pick and then the correct door will be revealed."
          "\n|?| represents a closed door, |X| a one with no prize and |O| the one with a prize"
          "\nTo pick a door, just input its number. Make sure to not pick the already opened one!"
          "\nNow we shall start!")
else: print("Then we shall start!")

# Цикл гри
while yesno:
    # Задання дверей та індексів неправильних дверей
    print("=" * 80)
    doors[random.randint(0,2)] = 1
    index.remove(doors.index(1))
    print(" 1   2   3"
          "\n|?| |?| |?|")
    guess = (int(input(f"{name}'s guess: "))-1)%3

    # Опрацювання першої здогадки
    doors[guess] = 1
    print(" 1   2   3")
    if doors.count(1) == 2:
        for i in doors:
            if i == 1: print("|?|", end=" ")
            elif i == 0: print("|X|", end=" ")
        doors[guess] = 0
    else:
        temp = random.choice(index)
        doors[temp] = 2
        for i in doors:
            if i: print("|?|", end=" ")
            else: print("|X|", end=" ")
        doors[temp] = 0
    guess = (int(input(f"\n{name}, would you like to change the door? Pick a new one or repeat your guess: "))-1)%3

    # Опрацювання другої здогадки, фінальний результат
    print(" 1   2   3")
    for i in doors:
        if i == 1: print("|O|", end=" ")
        elif i == 0: print("|X|", end=" ")
    if doors[guess]: print(f"\n{name}, you won a car!")
    else: print(f"Unfortunately, {name} only won a goat.")
    doors = [0,0,0]
    index = [0,1,2]
    yesno = input("Type anything to start a new game, type nothing stop stop playing: ")
