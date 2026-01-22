from opertion import add, subtract, multiply, divide
from advanced import power, square_root, modulo,factorial
from ui import get_number, show_menu
from history import add_to_history, show_history, clear_history

print("╔════════════════════════════╗")
print("║  ברוכים הבאים למחשבון!     ║")
print("║        גרסה 4.0            ║")
print("╚════════════════════════════╝")

while True:
    choice = show_menu()

    if choice == "0":
        print("להתראות!")
        break

    if choice in ["1", "2", "3", "4", "5","7", "8", "9"]:
        num1 = get_number("הכנס מספר ראשון: ")
        num2 = get_number("הכנס מספר שני: ")

        if choice == "1":
            result= add(num1, num2)
            print(f"תוצאה: {result}")
            add_to_history(f"{num1} + {num2}", result)
        elif choice == "2":
            result= subtract(num1, num2)
            print(f"תוצאה: {result}")
            add_to_history(f"{num1} - {num2}", result)
        elif choice == "3":
            result= multiply(num1, num2)
            print(f"תוצאה: {result}")
            add_to_history(f"{num1} * {num2}", result)
        elif choice == "4":
            result= divide(num1, num2)
            print(f"תוצאה: {result}")
            add_to_history(f"{num1} / {num2}", result)
        elif choice == "5":
            result= power(num1, num2)
            print(f"תוצאה: {result}")
            add_to_history(f"{num1} ** {num2}", result)
        elif choice == "6":
            num = get_number("הכנס מספר: ")
            result = square_root(num)
            print(f"תוצאה: {result}")
            add_to_history(f"{num} ** {num}", result)
        elif choice == "7":
            result= modulo(num1, num2)
            print(f"תוצאה: {result}")
            add_to_history(f"{num1} * {num2}", result)
        elif choice == "8":
            show_history()
        elif choice == "9":
            clear_history()
    else:
        print("!בחירה לא חוקית")

# result1 = add(5, 3)
# print(f"5 + 3 = {result1}")
# result2 = subtract(10, 4)
# print(f"10 - 4 = {result2}")
#
# print(f"6 * 7 = {multiply(6, 7)}")
# print(f"20 / 4 = {divide(20, 4)}")
# print(f"10 / 0 = {divide(10, 0)}")
#
# print("--- פעולות מתקדמות ---n")
# print(f"2 ^ 8 = {power(2, 8)}")
# print(f"√16 = {square_root(16)}")
# print(f"17 % 5 = {modulo(17, 5)}")