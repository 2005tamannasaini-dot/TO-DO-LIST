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
    task = input("Enter a Add Task:").lower().strip()
    if not task:
        print("Task cannot be empty!")

    else: 
        if any(t.lower() == task.lower() for t in tasks):
            print("Duplicate Task! Task already exists.") 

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

    try:
        task_number = int(input("Enter task number to update:"))  
        if task_number < 1 or task_number > len(tasks):
            print("Invalid! Update Number task.")   

        else:   
            while True:
                choose = input("confirm! Update This Task(yes/no):").lower() 
                if choose == "yes":
                    new_task = input("Enter New Task:").lower().strip()
                    if not new_task:
                        print("New-Task cannot be empty!")

                    else:
                        duplicate = False

                        for index, task in enumerate(tasks, start=1):
                            if index != task_number:
                                if task.lower() == new_task.lower():
                                    duplicate = True
                                    break

                        if duplicate:
                            print("Duplicate Task! Task already exists.")

                        elif tasks[task_number - 1] == new_task:
                            print("Task name is unchanged.")

                        else:
                            tasks[task_number - 1] = new_task
                            print("Task Updated Successfully!")
                            break

                elif choose == "no":
                    print("Task update cancelled.")           
                    break

                else:
                    print("Please! choose input yes or no.")             
                
    except ValueError:
            print("ValueError! Please choose only valid Number.")
            
            
def delete_task():
    if not tasks:
        print("Tasks Not Found.")
        return

    try:
        task_number = int(input("Enter Task Number to Delete:"))
        if task_number < 1 or task_number > len(tasks):
            print("Invalid ! delete Number task")  
                
        else:
            while True:
                choose = input("confirm! Delete This Task(yes/no):").lower()
                if choose == "yes":
                    tasks.pop(task_number - 1)                        
                    print("Task Deleted successfully!")
                    break 
                    
                elif choose == "no":
                    print("Task deletion cancelled.")   
                    break      
                else:
                    print("Please! choose input yes or no.")    
    except ValueError:
        print("ValueError! Please choose only valid Number.")

while True:  
    show_menu() 
  
    choice = input("Enter Your Choice:").strip()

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
        print("Invalid Choice! Please choose Between 1 to 5 number.")    