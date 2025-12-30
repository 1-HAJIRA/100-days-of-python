print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************
''')
print(" Welcome to Treasure Island\nYou arrive on a mysterious island whispered about in legends.Hidden somewhere on this island is an ancient treasure.\nThe sun is setting, and your mission is clear:\nFind the treasure… or perish trying.")
choice_1=input("You stand at a fork in the path. Do you want to go to right or Left")
if choice_1=="Right" or choice_1=="right":
    print("You confidently walk to the right, pushing through thick bushes. Suddenly, the ground beneath your feet gives way. You fall into a deep, hidden hole covered with leaves and vines. There is no way out.\nGame Over!")
else:
    choice_2=input("You take the left path, which leads you to a wide river blocking your way. The water is moving fast, and something beneath the surface stirs…, do you want to Swim or Wait?")
    if choice_2=="Swim" or choice_2=="swim":
        print("You jump into the river, determined to cross it quickly. Suddenly, sharp fins slice through the water. A giant trout attacks, pulling you underwater before you can react.\n💀 Game Over – Attacked by a trout.")
    else:
        print("You decide to wait patiently. After some time, a small wooden boat floats toward you, left behind by someone long ago. You safely cross the river and reach a mysterious cave with three doors.")
        choice_3=input("Each door glows faintly in a different color. Which door do you want to go through: Red, Yellow or blue")
        if choice_3=="Red" or choice_3=="red":
            print("You open the red door, and a blast of scorching heat rushes out. Flames engulf the room instantly. \n💀 Game Over – Burned by fire.")
        elif choice_3=="Blue" or choice_3=="blue":
            print("You step through the blue door and hear low growls echoing in the darkness. Before you can escape, wild beasts leap from the shadows.\n💀 Game Over – Eaten by beasts.")

        elif choice_3=="Yellow" or choice_3=="yellow":
            print("You open the yellow door, and golden light floods the room. Inside lies the legendary treasure, untouched for centuries. \n🎉 You Win – The treasure is yours!")

        else:
            print("The door collapses as soon as you touch it, sealing the cave forever.\n💀 Game Over – A wrong choice seals your fate.")