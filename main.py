import sys
import json

def add_task(des):
    tasks = []
    with open("json_file.json", "r") as f:
        tasks = json.load(f)
    if ceck_existance(des) != len(tasks):
        print("the task already exists!")
        return
    new_id = 0
    if len(tasks)>0:
        new_id = tasks[-1]["id"]+1
    new_task = {"id":new_id, "description":des, "status": "to do"}
    tasks.append(new_task)
    with open("json_file.json","w") as f:
        json.dump(tasks,f,indent=2)
    print("task added")

def delete_task(id):
    tasks = []
    id = int(id)
    with open("json_file.json","r") as f:
        tasks = json.load(f)
    if len(tasks) < 1:
        print("the task doesn't exist!")
        return
    else:
        for task in tasks:
            if task["id"]==id:
                tasks.remove(task)
                print(f"task with id: {id} deleted!")
                break
        for task in tasks[id:]:
            task["id"] -= 1
        with open("json_file.json","w") as f:
            json.dump(tasks,f,indent=2)

def list_tasks():
    with open("json_file.json","r") as f:
        tasks = json.load(f)
        for task in tasks:
            print(task)

def update_task(id, des):
    id = int(id)
    with open("json_file.json","r") as f:
        tasks = json.load(f)
    #range automatically exclude the last element
    for i in range(0,len(tasks)):
        if tasks[i]["id"] == id:
            tasks[i]["description"] = des
            with open("json_file.json","w") as f:
                json.dump(tasks,f,indent=2)
            print("task updated!")
            return
    print("task not found!")

def mark_in_progress(id):
    id = int(id)
    with open("json_file.json","r") as f:
        tasks = json.load(f)
    if(id<len(tasks)):
        for i in range(0, len(tasks)):
            if tasks[i]["id"]==id:
                tasks[i]["id"]=="in progress"
                with open("json_file.json","w") as f:
                    json.dump(tasks,f,indent=2)
                print("status changed!")

def mark_done(id):
    id = int(id)
    with open("json_file.json","r") as f:
        tasks = json.load(f)
    if(id<len(tasks)):
        for i in range(0, len(tasks)):
            if tasks[i]["id"]==id:
                tasks[i]["id"]=="done"
                with open("json_file.json","w") as f:
                    json.dump(tasks,f,indent=2)
                print("status changed!")

def list_done():
    with open("json_file.json","r") as f:
        tasks = json.load(f)
    done = [task for task in tasks if task["status"]=="done"]
    if __name__ == "__main__":
        print(done)
    else:
        return done

def list_todo():
    with open("json_file.json","r") as f:
        tasks = json.load(f)
    todo = [task for task in tasks if task["status"]=="to do"]
    if __name__ == "__main__":
        print (todo)
    else:
        return todo
    
    
def list_in_progress():
    with open("json_file.json","r") as f:
        tasks = json.load(f)
    in_progress = [task for task in tasks if task["status"]=="in progress"]
    if __name__ == "__main__":
        print(in_progress)
    else:
        return in_progress
    
    
def ceck_existance(des):
    tasks = []
    with open("json_file.json","r") as f:
        tasks = json.load(f)
    for index, task in enumerate(tasks):
        if task["description"]==des:
            return index
    return len(tasks)

try:
    with open("json_file.json","r"):
        pass
except FileNotFoundError:
    with open("json_file.json","w") as f:
        json.dump([],f)

if __name__ == "__main__":
    statemant = sys.argv[1]
    if(statemant=="list" and len(sys.argv)==2):
        list_tasks()
    if len(sys.argv)>2:
        argument = sys.argv[2]
        match statemant:
            case "add":
                add_task(argument)
            case "delete":
                if not argument.isdigit():
                    print("please enter a correct id!")
                    sys.exit(0)
                delete_task(argument)
            case "update":
                if len(sys.argv)>3:
                    update_task(argument, sys.argv[3])
            case "mark_in_progress":
                mark_in_progress(argument)
            case "mark_done":
                mark_done(argument)
            case "list":
                if sys.argv[2]=="done":
                    list_done()
                elif sys.argv[2]=="todo":
                    list_todo()
                elif sys.argv[2]=="in_progress":
                    list_in_progress()
            case _:
                print("please enter a valid function!")
    sys.exit(0)

