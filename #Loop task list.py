                                 #Loop task list
user_tasks = input("Enter your today tasks separated by a comma: \n").split(", ")
done_tasks = []
ongoing_tasks = []
for task in user_tasks:
    task_done_or_not = input(f"Did you finish {task}, (Yes or No) ")
    if task_done_or_not.lower() != 'yes' and task_done_or_not.lower() != 'no':
        print("Please type only (Yes, No)")
        exit()
    elif task_done_or_not.lower() == 'yes':
        print("Well done 👏")
        done_tasks.append(task)
    else:
        print("Why!! try not to postpone it 😒")
        ongoing_tasks.append(task)     
progress = input("Would you like to see your today progress? (Yes or No) ")
if progress.lower() != 'yes' and progress.lower() != 'no':
    print("Please type only (Yes, No)")
elif progress.lower() == 'yes':
    print(f" Your done tasks are {done_tasks}")
    print(f"Your ongoing tasks are {ongoing_tasks}")  
else:
    print("It's OK 🙃, as you wish 😊")
        
