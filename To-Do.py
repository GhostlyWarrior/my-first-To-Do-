import json

try:
    with open("tasks.txt", "r", encoding="utf-8-sig") as file:
        tasks = []
        tasks = json.load(file)   
except FileNotFoundError:
    tasks = []

def save_tasks(tasks):
    with open ("tasks.txt", "w", encoding = "utf-8-sig") as file:
        json.dump(tasks, file)
    
while True:
        print("1. Показать задачи \n2. Добавить задачу  \n3. Удалить задачу \n4. Выйти")

        if not tasks:
            print("Список задач пуст")

        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
        try:
            user = int(input("вариант "))
        except ValueError:
            print("Ошибка ввода: введено не числовое значение.")
            continue
    
        if user == 1:
            print(tasks)
        
        elif user == 2:
            us = input("что добавить? ")
            tasks.append(us)
            save_tasks(tasks)
                

        elif user == 3:   
            try:
                del_task = int(input("номер задачи: "))

                if del_task >= 1 and del_task <= len(tasks):
                    del tasks[del_task - 1] 

                    save_tasks(tasks)
                        
                else:
                    print("введена цифра вне диапазона")
            except ValueError:
                print("введена не цифра")
    
        elif user == 4:
            break

        else:
            print ("такого пункта нет в меню")