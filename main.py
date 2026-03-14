#Write a program to print the numbers in reverse order beginning from the number entered by the user.

r = int(input("What number do you want your maximum to be?"))

for i in range(r,0,-1):
    print(f"{i}")