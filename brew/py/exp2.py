def nandGate(x1, x2, x3, w1=1, w2=1, w3=1, t1=0, t2=1):
    inp1 = w1 * x1
    inp2 = w2 * x2
    inp3 = w3 * x3

    op1 = 1 if inp1 >= t1 else 0
    op2 = 1 if inp2 >= t1 else 0
    op3 = 1 if inp3 >= t1 else 0

    if op1 == 1 and op2 == 1 and op3 == 1:
        if t2 == 1:
            return 0
    return 1


def norGate(x1, x2, x3, w=-1, t1=1, t2=0):
    total = w * (x1 + x2 + x3)
    op = 1 if total >= t1 else 0
    return 1 if op >= t2 else 0


def andNotUsingNor(a, b):
    total = a*1 + b*(-1)
    return 1 if total >= 1 else 0


def printTruthTable(func, inputs=3):
    print("x1  x2  x3  |  output" if inputs == 3 else "x1  x2  |  output")
    for x1 in [0, 1]:
        for x2 in [0, 1]:
            if inputs == 3:
                for x3 in [0, 1]:
                    print(f" {x1}   {x2}   {x3}  |   {func(x1, x2, x3)}")
            else:
                print(f" {x1}   {x2}  |   {func(x1, x2)}")


while True:
    print("\n1. NAND Gate")
    print("2. NOR Gate")
    print("3. AND NOT (using NOR weights)")
    print("4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        printTruthTable(nandGate)
    elif choice == "2":
        printTruthTable(norGate)
    elif choice == "3":
        printTruthTable(andNotUsingNor, inputs=2)
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
