tasks = []
def display_menu():
    print ("\nTask Manneger")
    print("1. Add Task")
    print("2. View Tasks")
    print ("3. Mark Task As Complete")
    print("4. Delete Tasl")
    print("5. Exit")
    print("Enter your choice (1-5): ", end = "")
def add_task():
     description = input("Enter task description: "). strip()
     if description:
         task={
          "id":len(tasks)+1,
          "description":description,
          "status":"pending"
         }
         tasks.append(task)
         print(f"task '{description}' added succesfully")
     else:print ("Task description cannot be empty")
def view_tasks():
     if not tasks:
          print("No Tasks Saved")
     else: print ("\n Tasks:")
     print("ID | description | Status")
     print("-"*30)
     for task in tasks:
          print(f"{task ['id']}| {task ['description']}|{task['status']}")
def mark_task_as_complete():
    view_tasks()
    try: 
        task_id=int(input("Enter the task Id to mark as complete:")
                    .strip())
        for task in tasks:
            if task['id']==task_id:
                if task['status']=="Completed":
                        print(f"Task {task_id} is already completed.")
                else:
                    task['status']="Completed"
                    print(f"Task {task_id} marked as complete!")
                return
        print(f"No task found with ID {task_id}")
    except ValueError:
     print("Invalid input. Please enter a valid task ID")

def delete_task():
     view_tasks()
     try:
          task_id=int(input("Enter task ID to delete: ").strip())
          for i , task in enumerate(tasks):
               if task['id']==task_id:
                    deleted_task=tasks.pop(i)
                    print(f"Task {task_id}('{deleted_task['description']}')deleted successfully!")
                    for j,task in enumerate (tasks):
                         task['id']=j+1
                    return
          print(f"No task found with Id {task_id}.")
     except ValueError:
          print("invalid input. please enter a valid task ID.")
                
          
def main():
        while True:
            display_menu()
            choice = input().strip()
            if choice == '1':
                 add_task()
            elif choice == '2':
                 view_tasks()
            elif choice == '3':
                 mark_task_as_complete()
            elif choice == '4':
                 delete_task()
            elif choice=='5':
                print("Exiting Task Manneger. Goodbye!")
                break
            else:
                print("Invalid Choice, Please Try Again")

    

if __name__=="__main__":
     main()    