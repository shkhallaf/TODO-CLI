import json
from itertools import count
import sys
def read_from_file(file_name):
    try:
        file = open(f"{file_name}" , "r")
        data = file.read()
        file.close()
        if not data : 
            return write_in_file(file_name , "[]")
        return data
    except:
        return write_in_file(file_name , "[]")
    

def write_in_file(file_name , what_to_write  ):
    file = open(f"{file_name}" , "w")
    file.write(f"{what_to_write}")
    file.close()
    return what_to_write


def serialize (python_obj):
    return json.dumps(python_obj , indent=4)


def deserialize (json_obj):
    return json.loads(json_obj)


def list_tasks(file_name):
    #[1] Buy milk        - PENDING
    json_data = read_from_file(file_name)
    return deserialize(json_data)
     


def add_task (file_name , task_title):
    tasks = list_tasks(file_name)
    if tasks :
        last_ele = tasks[-1]
        ids = count(last_ele['id']+1)
    else :
        ids = count(1)
    new_task = {"id": next(ids) , "title" : task_title , "done":False}
    tasks.append(new_task)
    tasks = serialize(tasks)
    write_in_file(file_name , tasks)
    return f"Task added : [{new_task['id']}] {new_task['title']}"


def mark_as_done (file_name , task_id):
    tasks = read_from_file(file_name)
    deserialized_tasks = deserialize(tasks)
    for task in deserialized_tasks:
        if task['id'] == task_id:
            task['done']=True
            tasks = serialize(deserialized_tasks)
            write_in_file(file_name , tasks)
            return f"Task [{task_id}] marked as done"
    else :
        return f"Task with id [{task_id}] not found"
    
def delete_task (file_name , task_id):
    tasks = read_from_file(file_name)
    deserialized_tasks = deserialize(tasks)
    for index , task  in enumerate (deserialized_tasks):
        if task['id'] == task_id:
            del deserialized_tasks[index]
            tasks = serialize(deserialized_tasks)
            write_in_file(file_name , tasks)
            return f"Task [{task_id}] deleted"
    else :
        return f"Task with id [{task_id}] not found"


#   python todo.py add "Task title"
#   python todo.py list
#   python todo.py done <id>
#   python todo.py delete <id>

if __name__== '__main__':
    try:
        operation = sys.argv[1]
        if operation.lower() == "add":
            try:
                file_name = sys.argv[2]
                task_title = sys.argv[3]
                if task_title.isdigit():
                    raise ValueError ("task title must be string ")
                print (add_task(file_name , task_title))
            except IndexError :
                print ("file name and task title are required !")
            except ValueError as verr:
                print(verr)

        elif operation.lower() == "done":
            try:
                file_name = sys.argv[2]
                task_id = int(sys.argv[3])
                print (mark_as_done(file_name , task_id))
            except IndexError:
                print ("file name and task id are required !")
            except ValueError:
                print("task id must be integer")
        
        elif operation.lower() == "delete":
            try:
                file_name = sys.argv[2]
                task_id =int( sys.argv[3])
                print (delete_task(file_name , task_id))
            except IndexError :
                print ("file name and task id are required !")
            except ValueError :
                print("task id must be integer")

        elif operation.lower() == "list":
            try:
                file_name = sys.argv[2]
                data =  list_tasks(file_name )
                if data :
                    data =  [f"[{obj['id']}] {obj['title']} - { 'PENDING' if obj['done'] == False else 'DONE'}" for obj in data ] 
                    for ele in data :
                        print (ele)
                else :
                    print ("No Tasks Found")
            except IndexError:
                print ("file name is required !")
        else :
            print("Not defined operation")
    except:
        print ("the operation is required ")
    