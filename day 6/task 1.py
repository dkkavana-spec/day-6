name = input("enter your name: ")
goal = input("enter your daily goal: ")
with open("journal.txt", "a") as file:
    file.write(f"name: {name} | daily goal: {goal}\n")
        