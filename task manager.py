tasks = {}


def add_task():
    task = input("enter the name of your task: ")
    if task in tasks:
        print(f"{task} already exists")
    tasks.update({task:"todo"})


def update_task():

    task = input("enter the name of your task: ").lower()
    if task in tasks:
        pass
    else:
        print(f"{task} was not found")
        return
        
    decide = input("is your task done or in progress? ")

    if decide.lower() == "done":
        tasks.update({task:"done"})
    elif decide.lower() == "in progress":
         tasks.update({task:"in progress"})
    else:
        print(f"{decide} was not found , please enter done or in progress")

def delete_task():
     
    task = input("enter the name of your task: ").lower()
    if task in tasks:
        tasks.pop(task)
        print(f"{task} has been removed")
    else:
        print(f"{task} was not found")
        return
    
def show_tasks():
    print(tasks)


while True:
    print("1.add task\n2.update task\n3.show tasks\n4.delete task\n5.quit"  )

    option = input("choose your option(1,2,3,4,5): ")

    if option == "1":
        add_task()
    elif option == "2":
        update_task()
    elif option == "3":
        show_tasks()
    elif option == "4":
        delete_task()
    elif option == "5":
        print("quitting")
        break