import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
choices=[rock,paper,scissors]
choice=int(input("What do you choose? Type 0 for rock, 1 for paper and 2 for scissors:\n"))
if choice >= 0 and choice <=2 :
    print(choices[choice])

computer_choice=random.randint(0,2)
print(f"Computer chose:{choices[computer_choice]}")
if choice>2 or choice<0:
    print("Your entered an invalid number. You lose!")
elif choice==computer_choice:
    print("its a tie")
elif choice==0 and computer_choice==1:
    print("you lose")
elif choice==0 and computer_choice==2:
    print("you win!")
elif choice==1 and computer_choice==0:
    print("you win!")
elif choice==1 and computer_choice==2:
    print("you lose")
elif choice==2 and computer_choice==0:
    print("you lose")
elif choice==2 and computer_choice==1:
    print("you win!")