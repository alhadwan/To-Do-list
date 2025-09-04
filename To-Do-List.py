tasks = [] # a list that stores all tasks entered by the user

# This function asks the user to enter a task and adds it to the list
def addTask():
    task = input("Enter a task: ")
    tasks.append(task)

# This function displays all the tasks from the list
def viewTasks():
    if not tasks:
        print("The list is empty. Select option 1 to add a task.")
    else:
        print(len(tasks), "Task(s):\n")
        for task in tasks:
            print(task)

# This function deletes all the tasks from the list
def deleteTasks():
    if not tasks:
        print("The list is already empty. Select option 1 to add a task.")
    else:
        tasks.clear()
        print("All tasks deleted.")

# This function quits the application and thanks the user
def quitTasks():
    try:
        exit(0)
    except Exception as e:
        print("An error occurred while quitting tasks:", e)
    finally:
        print("Thanks for using the application")
       
# This function displays the menu options to the user and calls the respective functions
def menu():
    while True:
        print("\n")
        print("Please choose from the following options:")
        print("1. Add tasks")
        print("2. View tasks")
        print("3. Delete tasks")
        print("4. Quit application")
        print()
        try:
            option = int(input("Enter an option #: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
        else:
            if option == 1:
                addTask()
            elif option == 2:
                viewTasks()
            elif option == 3:
                deleteTasks()
            elif option == 4:
                quitTasks()
            else:
                print("Invalid option. Please select 1-4.")
        finally:
            pass 
print("\nWelcome to the TO-Do-List App")
menu()

    


