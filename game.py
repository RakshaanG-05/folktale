import random

print("WELCOME TO PENALTY SHOOTOUT!")
print("Score more goals than the computer in 5 rounds!")

name = input("Enter your player name: ")
if name == "":
    name = "Striker"

team = input("Enter your team name: ")
if team == "":
    team = "United"

print("\nWelcome " + name + " of " + team + "!")
print("Let's start the match!\n")

goals = 0
cpu_goals = 0
saves = 0
round_num = 1

while round_num <= 5:
    print("----------------------------------------")
    print("ROUND " + str(round_num) + " OF 5")
    print(team + ": " + str(goals) + " | CPU: " + str(cpu_goals))
    print("----------------------------------------")
    print("\nYour turn to kick!")
    print("1. Shoot Left")
    print("2. Shoot Middle")
    print("3. Shoot Right")
    kick = input("Pick 1, 2, or 3: ")
    print("\nChoose your shot power:")
    print("1. Normal Shot")
    print("2. Power Shot (riskier)")
    power = input("Pick 1 or 2: ")
    goalie = random.randint(1, 3)
    if kick == "1" or kick == "2" or kick == "3":
        if power == "2":
            miss = random.randint(1, 3)
            if miss == 1:
                print("OH NO! You kicked it over the crossbar!")
            else:
                if int(kick) == goalie:
                    print("WHAT A SAVE! The goalie stopped your power shot!")
                else:
                    print("TOP CORNER! Amazing power shot goal!")
                    goals = goals + 1
        else:
            if int(kick) == goalie:
                print("SAVED! The goalie guessed the right way!")
            else:
                print("GOAL! You scored!")
                goals = goals + 1
    else:
        print("You missed the ball completely!")
    print("\nYour turn to be the goalie!")
    print("1. Dive Left")
    print("2. Stay Middle")
    print("3. Dive Right")
    dive = input("Pick 1, 2, or 3: ")
    cpu_kick = random.randint(1, 3)
    if dive == "1" or dive == "2" or dive == "3":
        if int(dive) == cpu_kick:
            print("GREAT SAVE! You blocked the shot!")
            saves = saves + 1
        else:
            if cpu_kick == 1:
                print("CPU shot left and SCORED!")
            elif cpu_kick == 2:
                print("CPU shot down the middle and SCORED!")
            else:
                print("CPU shot right and SCORED!")
            cpu_goals = cpu_goals + 1
    else:
        print("You stood still and the CPU scored!")
        cpu_goals = cpu_goals + 1
    round_num = round_num + 1

if goals == cpu_goals:
    print("\n----------------------------------------")
    print("SUDDEN DEATH ROUND!")
    print("----------------------------------------")
    print("1. Shoot Left")
    print("2. Shoot Middle")
    print("3. Shoot Right")
    kick = input("Final shot! Pick 1, 2, or 3: ")
    goalie = random.randint(1, 3)
    if kick == "1" or kick == "2" or kick == "3":
        if int(kick) == goalie:
            print("SAVED! Sudden death missed!")
        else:
            print("SUDDEN DEATH GOAL!")
            goals = goals + 1
    else:
        print("You missed wide!")

print("\n========================================")
print("FINAL SCORE")
print(team + ": " + str(goals) + " | CPU: " + str(cpu_goals))
print("Total Saves Made: " + str(saves))
print("========================================")
if goals > cpu_goals:
    print("CONGRATULATIONS " + name + "! YOU WIN THE TROPHY!")
elif goals < cpu_goals:
    print("CPU WINS! Better luck next time, " + name + ".")
else:
    print("IT'S STILL A TIE!")