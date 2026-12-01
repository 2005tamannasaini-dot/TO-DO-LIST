## TO-DO LIST PROJECT
 
tasks = []

def show_menu():
    print("\n========== TO-DO LIST===========")
    print("1. ADD TASK")
    print("2.VIEW TASK ")
    print("3. UPDATE TASK")
    print("4. DELETE TASK")
    print("5. EXIT")
 
def add_task():
    task = input("Enter a Add Task:")
    if not task:
        print("Task cannot be empty!")

    else:    
        tasks.append(task)
        print("Task Added Successfully.")

def view_task():
    if not tasks:
        print("NO Found Task.")
    else:
        print("===Your Tasks===")
        for index, task in enumerate(tasks, start=1):
            print(f"\n{index}. {task}")
            

def update_task():
    if not tasks:
        print("No Tasks Found.")
        return
    
    old_task = input("Enter Task to Old:")

    if not old_task:
        print("Old-Task Cannot be empty!")

    else:    
        new_task = input("Enter New Task:")
        if not new_task:
            print("New-Task cannot be empty!")

        else:
            for task in tasks:
                if task.lower() == old_task.lower():
                    index = tasks.index(task)
                    tasks[index] = new_task
                    print("Task updated successfully!")
                    break

            else:
                print("Task not found.")

def delete_task():
    delete_task = input("Enter Task to Delete.")
    if not delete_task:
        print("Delete-Task cannot be empty!")

    else:    
        if not tasks:
            print("No Tasks Found .")

        else:
            for task in tasks:
                if task.lower() == delete_task.lower():
                    tasks.remove(task)    
                    print("Task Deleted successfully!")
                    break
            else:
                print("Task not found.")        


while True:  
    show_menu() 
  
    choice = input("Enter Your Choice:")

    if choice == "1":
        add_task()
        
    elif choice == "2":
        view_task()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("To-Do List Closed.")  
        break      

    else:
        print("Invalid Choice.")    