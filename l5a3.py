dvidend = int(input("Enter a number: "))
dvisior = int(input("Enter a number: "))

if dvisior == 0:
    print("Cannot divide by Zero")
else:
    quationt = 0
    remaining = dvidend

    while remaining>=dvisior:
        remaining -= dvisior
        quationt += 1

    print("Quotient: ", quationt)
    print("Remainder: ", remaining)
