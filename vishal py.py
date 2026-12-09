pin = "1234"
attempts = 3

while attempts > 0:
    entered = input("enter pin: ")
    if entered == pin:
        print("access granted!")
        break
    attempts -= 1
    print(f"Wrong pin. {attempts} attempts left.")
else:
    print("too many failed attempts. Card locked!")
