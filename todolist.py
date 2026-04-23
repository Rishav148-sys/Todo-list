#Mini project : To-do List
todo = []

while(True):
    print("\n 1. Add 2. Show 3. Remove 4. Exit")
    choice = int(input("Choice :"))

    if choice == 1:
        task = input("Enter task: ")
        todo.append(task)
        print("Task added!")

    elif choice == 2:
        print("Your Tasks : ")
        for i in todo:
            print("-", i)

    elif choice == 3:
        task = input("Enter the task to be removed : ")
        if task in todo:
            todo.remove(task)

        else:
            print("Not found")

    elif choice == 4:
        print("You are exitig the todo list app")
        break

    else:
        print("Invalid choice.Try again!")
