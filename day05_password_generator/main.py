import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password_2?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

#Easy (password generation in same order as the input)
password_1=""
for j in range(0,nr_letters):
     password_1+=random.choice(letters)
for k in range(0,nr_symbols):
     password_1+=random.choice(symbols)
for i in range(0,nr_numbers):
     password_1+=random.choice(numbers)

print(password_1)

#Hard (password generation with shuffled string)
password_2= ""
for j in range(0,nr_letters):
     password_2+=random.choice(letters)
for k in range(0,nr_symbols):
     password_2+=random.choice(symbols)
for i in range(0,nr_numbers):
     password_2+=random.choice(numbers)

jumbled_string=list(password_2)
random.shuffle(jumbled_string)
new_password="".join(jumbled_string)
print(new_password)