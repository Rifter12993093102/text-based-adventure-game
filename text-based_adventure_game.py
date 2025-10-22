"""
Filename: text-based_adventure_game.py
Author: <Samuel Richardson>
Created: <09/18/2025>
Finished: <10/1/2025>
Instructor: Holtslander
Description:
    <In this game, you investigate the disappearances of many townspeople from your village. Eventually, you get led to an old dungeon, filled to the brim with loot and danger. When you enter, you can go into either the water filled room, dark room, or the final boss room. The water filled room has a genie inside, or barrels for you to loot. The dark room can either be a giant pit that instantly kills you, or a loot room with the sword of zeus, which allows you to cast smite, a super deadly spell capable of killing almost anything in a single hit. The final boss is the leader behind it all, Arthur Luerq. If you defeat him, he releases all of the missing villagers and you are regarded as a hero in your village.>
Dependencies: none
"""


from random import randint
import sys
battlebegin = 0
player = input("before we begin, what is your name?")
print(f"okay {player}, lets begin! To play, youll pick the number choice you want!")
clss = input("what class would you like? \n (1) Barbarian (Strong, loads of HP, but low intelligence and agility) \n (2) Wizard (Not strong, small HP amount, has spells, high intelligence)\n (3) Bard (Medium HP amount, kinda strong, has spells)")
clss = int(clss)
arthur = 1
fintutorial = 0
lootroomspells = 0
weapondmg = 0
hassmite = 0
darkroomexplored = 0
waterroomexplored = 0
arthurhp = 1000
arthursmdmg = 50
dmgdone = 0
if clss == 1:
    hp = 250
    mdmg = 200
    mana = 25
    speed = 75
    agility = 35
    intelligence = 25
    magicdamage = 0
    clssname="barbarian"
elif clss == 2:
    hp = 150
    mdmg = 50
    mana = 150
    speed = 45
    agility = 55
    intelligence = 75
    spells = range(1, 2)
    magicdamage = 0
    clssname="wizard"
elif clss == 4:
    hp = 2000
    mdmg = 5000
    mana = 1500
    speed = 10000
    agility = 1500
    intelligence = 1500
    spells = range(1, 4)
    magicdamage = 1000
    hassmite=1
    clssname="developer"
else:
    hp = 175
    mdmg = 100
    mana = 75
    speed = 55
    agility = 65
    intelligence = 55
    spells = range(3, 4)
    magicdamage = 0
    clssname="bard"
darkroomkill = randint(1, 100)
darkroomkill = int(darkroomkill)
def mainroom():
    global whereugoman
    global waterroomexplored
    global darkroomexplored
    if waterroomexplored ==0  and darkroomexplored ==0:
        print("\n\nAs you enter the first room, you are immediately hit with a slight cold wind. Torches illuminate the room slightly. There are three doors, left, right, and straight ahead. To the left, you see water slowly seeping under the doorway. To the right, nothing can be seen, the room seems to be pitch black. In front of you, you hear wolves barking. Where do you go?")
        whereugoman = input("(1) Water room \n (2) Wolves \n (3) Dark room")
        whereugoman = int(whereugoman)
        if whereugoman == 1:
            waterroom()
        if whereugoman == 3:
            darkroom()
        if whereugoman == 2:
            finalbossroom()
    if waterroomexplored == 1 and darkroomexplored ==1:
        print("\n\n\nYou're now left in the main room, with only one door left. Where do you wish to go?")
        whereugoman = input("Where will you go? \n \n (1) Wolves")
        whereugoman = int(whereugoman)
        if whereugoman==1:
            finalbossroom()
        else:
            print("trying to run eh? Nice try!")
            finalbossroom()
    if waterroomexplored == 1 and darkroomexplored ==0:
        print("\n\nAs you exit the room, you look at the other two possible options.")
        whereugoman=input("Where will you go? \n(1)Wolves \n(2)Dark room")
        if whereugoman==1:
            finalbossroom()
        else:
            darkroom()
    if waterroomexplored==0 and darkroomexplored==1:
        print("\n\nAs you exit the room, you look at the other two possible options")
        whereugoman1 = input("Where will you go? \n(1)Water room \n(2)Wolves room")
        whereugoman1=int(whereugoman1)
        if whereugoman1 == 1:
            waterroom()
        else:
            finalbossroom()
def arthurdmgcalculator():
    global hp
    global arthursdmg
    print("Its arthurs turn!")
    arthurrand = randint(20, 30)
    newarthurdmg = arthurrand
    print(f"Arthur did {newarthurdmg} damage to you!")
    hp = hp - newarthurdmg
    print(f"You now have {hp} HP!")

def waterroom():
    global weapondmg
    global hp
    global agility
    global intelligence
    global magicdamage
    global dmgdone
    global magicdamage
    global speed
    global waterroomexplored
    global agility
    global intelligence
    global lootroomspells
    print("\n\n\n\n\n\nAs you enter the room, you see a small river illuminated by a small crack in the ceiling, pouring in moonlight. You see small barrels in the corner of the room, what seems to be a golden lamp on a pedistal..")
    whatudo = input("do you \n (1) Loot the barrels \n (2) touch the lamp \n (3) leave")
    whatudo = int(whatudo)
    if whatudo == 1:
        print("you walk over to the barrels. As you open them, you find...")
        loot = randint(0, 100)
        if loot == range(0, 25):
            print("You got an iron sword! +25 to all melee damage!")
            weapondmg = mdmg + 25
        elif loot == range(25, 40):
            print("You got a wand! +15 to all magic damage and +25 mana!")
            magicdamage = intelligence + 15
        elif loot == range(40, 80):
            print("you got an uncooked steak! it added 15 hp to your health!")
            hp = hp + 15
        else:
            print("you got an iron chestplate! it added 25 hp to your health, but it subtracted 15 of your speed!")
            speed = speed - 15
            hp = hp + 25
    if whatudo == 2:
        print("As you approach the lamp, a blue smoke appears from it. You swat away most of it, and when the air is clear you see a genie! 'You have 1 wish my friend! What'll it be?'")
        wish = input("(1) Intellect \n (2) Power \n (3) Magic")
        wish = int(wish)
        if wish == 1:
            print("As you say your wish, youre surrounded by a thick golden fog. When it settles, you feel smarter. You know many things you didnt know before!")
            agility = agility + 25
            intelligence = intelligence + 35
        elif wish == 2:
            print("You're surrounded with a thick red smoke. When it dissapears, you feel stronger, your items feel lighter, and you feel taller to! The genie is nowhere to be found after")
            speed = speed + 15
            mdmg = mdmg + 25
        else:
            print( "As you utter your wish, you're surrounded with a thick blue smoke. When you  can see again, you feel smarter. You now know a spell you didn't before, illuminate!")
            lootroomspells = 1
    if whatudo == 3:
        print("You think theres nothing nearby")
        waterroomexplored = 1
        mainroom()
    print("You decide to leave the room")
    waterroomexplored=1
    mainroom()
def meleedmgcalculator():
    global arthurhp
    randatk=randint(1,50)
    meleedamage = mdmg + randatk
    arthurhp = arthurhp - meleedamage
    print(f"You did {meleedamage} damage")
    arthurdead()

def darkroom():
    global room
    global lootroomspells
    global darkroomexplored
    global mdmg
    global hassmite
    global magicdamage
    print("you enter the pitch black room. As you walk in, you cannot see anything. Do you explore?")
    room = randint(0, 100)
    room = int(room)
    if lootroomspells == 1:
        print("or, you could light up the room using illuminate!")
        lightupdark = input("would you like to? \n (1) yes (2)no")
        lightupdark = int(lightupdark)
        if lightupdark == 1:
            print("you can now see the room!")
            if darkroomkill <= 75:
                print("the room is a giant hole in the floor, you definitely would've died if you fell in.")
                print("you decide to walk back to the main room")
                darkroomexplored = 1
            else:
                print("the room has one chest in it! would you like to open it?")
                open = input("(1) open the chest \n (2) leave")
                open = int(open)
                if open == 1:
                    print("You open the chest to find the sword of zeus! You can now cast smite, which deals 230 damage!")
                    darkroomexplored = 1
                    mdmg = mdmg + 80
                    hassmite = 1
                else:
                    print("As you decide to leave, the floor gives out beneath you! You fall to your doom!")
                    sys.exit
        if lightupdark == 2:
            print("You decided not to light up the room")
            sys.exit
            print("Right as you feel at ease, the floor gives out beneath you! You fall to your doom!")
    else:
        explore = input("(1) yes \n (2) no")
        explore = int(explore)
        if explore == 1:
            print("you decided to explore!")
            if darkroomkill >= 45:
                print("As you step into the room, the floor gives out, leaving you to fall to your doom. While everything already seems dark, you feel a sharp pain in your legs, then it dissapears, leaving you in pure darkness")
                sys.exit()
            else:
                print("As you step inside of the room, you trace the walls. You feel the outline of a small box, do you open it?")
                open = input("(1) open the chest \n (2) leave")
                open = int(open)
                if open == 1:
                    print("You opened the chest to find the sword of zeus! You can now cast smite, which deals 230 damage!")
                    mdmg = mdmg + 80
                    hassmite = 1
                else:
                    print("as you step through the room, you dont find anything else")
            print("you go to leave the room")
            darkroomexplored = 1
            mainroom()
        else:
            print("As you start to head out of the room, the floor gives out beneath you! You fall to your doom!")
            sys.exit()
def finalbossroom():
    print("As you enter the room, you immediately notice a massive colosseum. You see the missing people in cages, each cage hanging from the ceiling. At the end of the room, you see a man with two wolves on leashes.\nHe immediately stands up and beckons you over to him.\n His name?\nArthur Luerq")
    while arthur == 1:
        if hp <= 0:
            print("As Arthur stands over your battered and bruised body, he lets out a small laugh. All you can hear as the world fades to black, is the sound of laughter and pleas for help")
            sys.exit()
        else:
            if clss == 1:
                # Barbarian
                if hassmite == 0:
                    beforeturnrecharge()
                    attackasbarbarian()
                    arthurdmgcalculator()
                    arthurdead()
                if hassmite == 1:
                    beforeturnrecharge()
                    attackasbarbarianwithsmite()
                    arthurdmgcalculator()
                    arthurdead()
            elif clss == 2:
                # Wizard
                if hassmite == 0:
                    beforeturnrecharge()
                    attackaswiz()
                    arthurdmgcalculator()
                    arthurdead()
                if hassmite == 1:
                    beforeturnrecharge()
                    attackaswizwithsmite()
                    arthurdmgcalculator()
                    arthurdead()
            elif clss == 4:
                # dev class
                if hassmite == 0:
                    beforeturnrecharge()
                    attackasdev()
                    arthurdmgcalculator()
                    arthurdead()
                if hassmite == 1:
                    beforeturnrecharge()
                    attackasdevwithsmite()
                    arthurdmgcalculator()
                    arthurdead()
            else:
                # Bard
                if hassmite == 0:
                    beforeturnrecharge()
                    atkasbard()
                    arthurdmgcalculator()
                    arthurdead()
                if hassmite == 1:
                    beforeturnrecharge()
                    attackasbardwithsmite()
                    arthurdmgcalculator()
                    arthurdead()
        if arthur == 0:
            print("You have defeated Arthur Luerq!")
            print("As Arthur falls to his knees, he lets out a smile, compliments you on your fighting ability, and snaps his fingers.\nAll of the cages open magically, and the missing civilians thank you for your service. As you return to the town, you're recognized as a hero. \nCongrats!")
            sys.exit()


def attackaswiz():
    print(f"\n\n\n\n\n\n\n\nArthur has {arthurhp} hp!")
    print("its your turn!")
    atk = input("How will you attack him? \n(1)Melee \n(2)Fireball \n(3)Magic Missile")
    beforeturnrecharge()
    atk = int(atk)
    if atk == 1:
        meleedmgcalculator()
    if atk == 2:
        fireballdmgcalculator()
    if atk == 3:
        magicmissilecalculator()
def attackaswizwithsmite():
    print(f"\n\n\n\n\n\n\n\nArthur has {arthurhp} hp!")
    print("its your turn!")
    atk = input("How will you attack him? \n(1)Melee \n(2)Fireball \n(3)Magic Missile \n(4)Smite")
    atk = int(atk)
    beforeturnrecharge()
    if atk == 1:
        meleedmgcalculator()
    if atk == 2:
        fireballdmgcalculator()
    if atk == 3:
        magicmissilecalculator()
    if atk == 4:
        smitedmgcalculator()
def attackasbarbarianwithsmite():
    print(f"\n\n\n\n\n\n\n\nArthur has {arthurhp} hp!")
    print("its your turn!")
    atk = input("How will you attack him? \n(1)Melee \n(2)Smite")
    atk = int(atk)
    beforeturnrecharge()
    if atk == 1:
        meleedmgcalculator()
    if atk == 2:
        smitedmgcalculator()
    else:
        meleedmgcalculator()
def attackasbardwithsmite():
    print(f"\n\n\n\n\n\n\n\nArthur has {arthurhp} hp!")
    print("Its your turn!")
    atk = input("How will you attack him? \n(1)Melee \n(2)Heal \n(3)Power Chord \n(4)Smite")
    atk = int(atk)
    if atk == 1:
        meleedmgcalculator()
    if atk == 2:
        healspell()
    if atk == 3:
        powerchorddmgcalculator()
    if atk==4:
        smitedmgcalculator()
def attackasdevwithsmite():
    print(f"\n\n\n\n\n\n\n\nArthur has {arthurhp} hp!")
    print("Its your turn!")
    atk = input("How will you attack him? \n(1)Melee \n(2)Fireball \n(3)MagicMissile \n(4)Heal \n(5)Power chord \n(6)Smite")
    atk = int(atk)
    beforeturnrecharge()
    if atk == 1:
        meleedmgcalculator()
    if atk == 2:
        fireballdmgcalculator()
    if atk == 3:
        magicmissilecalculator()
    if atk == 4:
        healspell()
    if atk == 5:
        powerchorddmgcalculator()
    else:
        smitedmgcalculator()
def attackasbarbarian():
    print(f"\n\n\n\n\n\n\n\nArthur has {arthurhp} hp!")
    print("its your turn!")
    atk = input("How will you attack him? \n(1)Melee")
    atk = int(atk)
    beforeturnrecharge()
    if atk == 1:
        meleedmgcalculator()
    else:
        meleedmgcalculator()


def smitedmgcalculator():
    global intelligence
    global arthurhp
    global mdmg
    global mana
    global hassmite
    global clss
    if mana<=99:
        print("You dont have enough mana to use this move!")
        if clss==1:
            if hassmite==1:
                attackaswizwithsmite()
            else:
                attackasbarbarian()
        if clss==2:
            if hassmite==1:
                attackaswizwithsmite()
            else:
                attackaswiz()
        if clss==3:
            if hassmite==1:
                attackasbardwithsmite()
            else:
                atkasbard()
        if clss==4:
            if hassmite==1:
                attackasdevwithsmite()
            else:
                attackasdev()
    else:
        smiterand = randint(2, 300000000)
        smitedmg1 = smiterand + intelligence + mdmg
        smitedmg2 = smitedmg1 * 17
        arthurhp = arthurhp - smitedmg2
        print(f"You did {smitedmg2} damage!")
        mana=0


def attackasdev():
    print(f"\n\n\n\n\n\n\n\nArthur has {arthurhp} hp!")
    print("Its your turn!")
    atk = input("How will you attack him? \n(1)Melee \n(2)Fireball \n(3)MagicMissile \n(4)Heal \n(5)Power chord")
    atk = int(atk)
    beforeturnrecharge()
    if atk == 1:
        meleedmgcalculator()
    if atk == 2:
        fireballdmgcalculator()
    if atk == 3:
        magicmissilecalculator()
    if atk == 4:
        healspell()
    if atk == 5:
        powerchorddmgcalculator()
    else:
        smitedmgcalculator()


def atkasbard():
    print(f"\n\n\n\n\n\n\n\nArthur has {arthurhp} hp!")
    print("Its your turn!")
    atk = input("How will you attack him? \n(1)Melee \n(2)Heal \n(3)Power Chord")
    atk = int(atk)
    beforeturnrecharge()
    if atk == 1:
        meleedmgcalculator()
    if atk == 2:
        healspell()
    if atk == 3:
        powerchorddmgcalculator()


def healspell():
    global hp
    global mana
    if mana<=49:
        print("You dont have enough mana to use this move!")
        if clss==1:
            if hassmite==1:
                attackaswizwithsmite()
            else:
                attackasbarbarian()
        if clss==2:
            if hassmite==1:
                attackaswizwithsmite()
            else:
                attackaswiz()
        if clss==3:
            if hassmite==1:
                attackasbardwithsmite()
            else:
                atkasbard()
        if clss==4:
            if hassmite==1:
                attackasdevwithsmite()
            else:
                attackasdev()
    else:
        randatk = randint(1, 50)
        hp = hp + randatk + intelligence
        print(f"You now have {hp} hp!")
        mana=int(mana)
        mana=mana-50


def powerchorddmgcalculator():
    global arthurhp
    global mana
    if mana <= 49:
        print("You dont have enough mana to use this move!")
        if clss == 1:
            if hassmite == 1:
                attackaswizwithsmite()
            else:
                attackasbarbarian()
        if clss == 2:
            if hassmite == 1:
                attackaswizwithsmite()
            else:
                attackaswiz()
        if clss == 3:
            if hassmite == 1:
                attackasbardwithsmite()
            else:
                atkasbard()
        if clss == 4:
            if hassmite == 1:
                attackasdevwithsmite()
            else:
                attackasdev()
    else:
        powerchord = randint(1, 45)
        powerchorddmg = powerchord + mdmg + intelligence + magicdamage
        arthurhp = arthurhp - powerchorddmg
        print(f"You did {powerchorddmg} damage!")
        mana=mana-50
        arthurdead()


def fireballdmgcalculator():
    global arthurhp
    global mana
    if mana >=50:
        fireballdmgdone = 75 + intelligence + magicdamage
        arthurhp = arthurhp - fireballdmgdone
        print(f"You did {fireballdmgdone} damage!")
        mana=mana-80
        arthurdead()
    else:
        print("You dont have enough mana to use this!")
        if clss==1:
            if hassmite==1:
                attackasbarbarianwithsmite()
            else:
                attackasbarbarian()
        elif clss==2:
            if hassmite==1:
                attackaswizwithsmite()
            else:
                attackaswiz()
        elif clss==3:
            if hassmite==1:
                attackasbardwithsmite()
            else:
                atkasbard()
        elif clss==4:
            attackasdev()

def arthurdead():
    global arthur
    if arthurhp <= 0:
        arthur = 0
    else:
        arthur = 1

def beforeturnrecharge():
    global hp
    global mana
    managained=15
    mana=managained+mana
    hpgained=10
    hp=hpgained+hp
    print(f"You gained {managained} mana and {hpgained} HP, so you now have {hp} HP and {mana} mana!")
def magicmissilecalculator():
    global arthurhp
    global mana
    if mana <= 79:
        print("You dont have enough mana to use this move!")
        if clss == 1:
            if hassmite == 1:
                attackaswizwithsmite()
            else:
                attackasbarbarian()
        if clss == 2:
            if hassmite == 1:
                attackaswizwithsmite()
            else:
                attackaswiz()
        if clss == 3:
            if hassmite == 1:
                attackasbardwithsmite()
            else:
                attackasbard()
        if clss == 4:
            if hassmite == 1:
                attackasdevwithsmite()
            else:
                attackasdev()
    else:
        randatk = randint(1, 50)
        magicmissiledmg =intelligence + randatk + magicdamage
        magicmissiledmg = (magicmissiledmg * 3)
        arthurhp = arthurhp - magicmissiledmg
        mana=mana-80
        print(f"You did {magicmissiledmg} damage")



"opening"
print(f"\n \n \n\n\n\n\nYou, {player} the {clssname}, have been hired to investigate the disappearance of many residents in your town. Eventually, your leads send you to an old dungeon...")
print("\nAs you approach the door, you realize it is locked. You notice two guards sleeping near you, one with a key around its neck. What do you do?")
opt1 = input("do you \n (1)wake them up? \n (2)try to take the key from them? \n (3)attempt to break down the door?")
opt1 = int(opt1)
if opt1 == 1:
    print("\n \n \n \n \n \nthe guards wake up and immediately draw their weapons!")
    enemy1hp = 50
    enemy1spd = 30
    enemy1str = 60
    enemy2hp = 50
    enemy2spd = 30
    enemy2str = 60
    option1 = input("\n\n\n\n\n its your turn! do you want to attack? (1 yes or 2 no)")
    option1 = int(option1)
    if option1 == 1:
        print("the enemies got scared and ran away, dropping their weapons and the key in front of you!")
        print("you pick up the new items, and you can now use the spear!")
        weapondmg = 15
        mainroom()
    else:
        print("The enemies attack you! As you fall to the ground, battered and bruised. The guards laugh, and just like that, the world fades to black.")
        sys.exit
elif opt1 == 2:
    print("\n\n\n\n\n\n\n\n\n you attempt to take the key from them!")
    takekey = agility + randint(1, 30)
    if takekey >= 70:
        print("you successfully took the key from them!")
        mainroom()
    else:
        print("you failed to take the key, and the guards woke up!")
        enemy1hp = 50
        enemy1spd = 30
        enemy1str = 60
        enemy2hp = 50
        enemy2spd = 30
        enemy2str = 60
        option1 = input("\n\n\n\n\n its your turn! do you want to attack? (1 yes or 2 no)")
        option1 = int(option1)
        if option1 == 1:
            print("the enemies got scared and ran away, dropping their weapons and the key in front of you!")
            print("you pick up the new items, and you can now use the spear!")
            weapondmg = 15
            mainroom()
        else:
            print("The enemies attack you! As you fall to the ground, battered and bruised. The guards laugh, and just like that, the world fades to black.")
            sys.exit
if opt1 == 3:
    print("you attempt to break down the door")
    mdmg = int(mdmg)
    doordown = mdmg + randint(1, 20)
    if doordown >= 70:
        print("you successfully took broke the door down!")
        mainroom()
    else:
        print("you failed to break the door down, the enemies heard you and woke up!")
        enemy1hp = 50
        enemy1spd = 30
        enemy1str = 60
        enemy2hp = 50
        enemy2spd = 30
        enemy2str = 60
        option1 = input("\n\n\n\n\n its your turn! do you want to attack? (1 yes or 2 no)")
        option1 = int(option1)
        if option1 == 1:
            print("the enemies got scared and ran away, dropping their weapons and the key in front of you!")
            print("you pick up the new items, and you can now use the spear!")
            weapondmg = 15
            mainroom()
        else:
            print("The enemies attack you! As you fall to the ground, battered and bruised. The guards laugh, and just like that, the world fades to black.")
            sys.exit
