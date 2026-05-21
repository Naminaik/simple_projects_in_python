task_list =  []

def show_menu():
    print("\n1.Add a Task")
    print("2.view Tasks")
    print("3.Mark Task as Complited")
    print("4.Delete Task")
    print("5.Exit\n")
    return 0 


def add_task():
    ask_task=input("Enter your task name: ")
    
    task = {
            "name":ask_task,
            "completed":False
        }
    task_list.append(task)
    print("Task is added successfully")



def view_tasks():
    if not task_list:
        print("no task available")
        return 
    else:
        for index,i  in enumerate(task_list, start=1):
            print(f"{index},{i}")
          


def mark_completed():
    task_num_mark=int(input("Enter a task number to mark: "))
    
    if 1<= task_num_mark <=len(task_list):
        task_list[task_num_mark -1]["completed"]=True
        print("Task marked as completed")
    else:
        print("Invalid task number")
        


def delete_task():
    task_num_del=int(input("Enter the num of task u want to remove: "))
    
    if 1<= task_num_del <=len(task_list):
        task_list.pop(task_num_del -1)
        print("Task deleted successfully")
    else:
        print("Invalid task number")



while True :
    show_menu()
   
       
    user_choice = int(input("Enter your choice: "))
       
    if user_choice == 1:
         add_task()
    elif user_choice ==2:
        view_tasks()
    elif user_choice == 3:
        mark_completed()
    elif user_choice == 4:
        delete_task()
    elif user_choice == 5:
        print("Exiting program...")
        break
    else:
        print("Invalid choice")                   
          
              
            
        