##Characters (use : because this ia a key not a variable)

from secrets import choice
import random
import time

c1 = {"name": "Hiro", "health": 100, "attack1": 25, "weapon1": "Jet Thruster", "attack2": 30, "weapon2": "Shield"}
c2 = {"name": "Baymax", "health": 100, "attack1": 24, "weapon1": "Rocket Fist", "attack2": 34, "weapon2": "Wing Sword"}
c3 = {"name": "Professor Callahan", "health": 100, "attack1": 28, "weapon1": "Microbots Spear", "attack2": 32, "weapon2": "Microbots Shield"}
all_char = [c1, c2, c3]

#Game Title and Character Selection
title = """
Welcome to the Big Hero 6 Combat Game! ♡
 _______  ___   _______    __   __  _______  ______    _______    ___     
|  _    ||   | |       |  |  | |  ||       ||    _ |  |       |  |   |    
| |_|   ||   | |    ___|  |  |_|  ||    ___||   | ||  |   _   |  |   |___ 
|       ||   | |   | __   |       ||   |___ |   |_||_ |  | |  |  |    _  |
|  _   | |   | |   ||  |  |   _   ||    ___||    __  ||  |_|  |  |   | | |
| |_|   ||   | |   |_| |  |  | |  ||   |___ |   |  | ||       |  |   |_| |
|_______||___| |_______|  |__| |__||_______||___|  |_||_______|  |_______|
"""

print(title)
print("Pick your character... \n")
print(f"1.{c1['name']} \n  Hp: {c1['health']} \n  Weapons: {c1['weapon1']} and {c1['weapon2']} \n")
print(f"2.{c2['name']} \n  Hp: {c2['health']} \n  Weapons: {c2['weapon1']} and {c2['weapon2']} \n")
print(f"3.{c3['name']} \n  Hp: {c3['health']} \n  Weapons: {c3['weapon1']} and {c3['weapon2']} \n")

#Choosing and Copying Character into new variable to keep the character stats the same for each game

pchoice = int(input("\nEnter the number of your chosen character [1-3]: "))
echoice = int(input("Enter the number of your enemy character [1-3]: "))
time.sleep(1)

player = all_char[pchoice - 1].copy()
enemy = all_char[echoice - 1].copy()

#Battle Intro
print(f"\n\nYou have chosen {player['name']} and your enemy is {enemy['name']}! \n\n-----Let the battle begin!----- \n[ {player['name']} vs {enemy['name']} ] \n")

#while loop so if player or enemy is not 0 health it will loop
while player['health'] > 0 and enemy['health'] > 0:
    print(f"---HP of {player['name']}: {player['health']} | HP of {enemy['name']}: {enemy['health']}--- \n")
    time.sleep(2)
    #Picking Player's Weapon
    print(f"Pick your weapon : \n1. {player['weapon1']}, ATK: {player['attack1']}\n2. {player['weapon2']}, ATK: {player['attack2']}\n")
    time.sleep(2)
    wchoice = int(input("Enter the number of your chosen weapon [1-2]: "))

    #for the damage for each weapon
    if wchoice == 1:
        dmg = player['attack1']
    else:
        dmg = player['attack2']
    
    #reduce enemy health
    enemy['health'] = enemy['health'] - dmg
    print(f"\n{player['name']} used {player['weapon1']} and dealt {dmg} damage! \n")
    time.sleep(2)

    #striking back
    print(f"{enemy['name']} is striking back... \n")
    time.sleep(2)

    #enemy weapon choice
    ewchoice = random.randint(1, 2)
    if ewchoice == 1:
        ew = enemy['weapon1']
        edmg = enemy['attack1']
    else:
        ew = enemy['weapon2']
        edmg = enemy['attack2']

    #reduce player health
    player['health'] = player['health'] - edmg
    print(f"{enemy['name']} used {ew} and dealt {edmg} damage! \n")
    time.sleep(2)

    print(f"{player['name']}'s health is reduced by {edmg}! \n")
    time.sleep(2)

    #if tie
    if player['health'] == enemy['health']:
        print("It's a tie! Both players have been defeated!\n Be careful next time!!!!!! \n")
        time.sleep(1.5)

    #critical
    if player['health'] < enemy['health']:
        print("Critical Hit! ⚠️ \nYour health is lower than your enemy's! Choose carefully! \n")
        time.sleep(1.5)

    if player['health'] <= 0:
        print("-----Game Over-----\n")
    else:
        print("-----Next Round!----- \n")
    time.sleep(3)

    #Winning and Losing
    if player['health'] <= 0:
        print(f"{player['name']} has been defeated!☹️ \n")
        print(f"{enemy['name']} wins!😈 \n")
    elif enemy['health'] <= 0:
        print(f"{enemy['name']} has been defeated!🥳 \n")
        print(f"{player['name']} wins!🎉 \n")
    