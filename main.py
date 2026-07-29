import sys
import json
from app import app, models, db
import sqlalchemy as sa

def add_task (des):
    with app.app_context():
        db.session.add(models.Tasks(description=des, status='to do'))
        db.session.commit()

def delete_task(id):
    with app.app_context():
        query = sa.Delete(models.Tasks).where(models.Tasks.id==id)
        db.session.execute(query)
        db.session.commit()

#select()-> returns a result iterator
#all()-> convert into plain list

def list_tasks():
    with app.app_context():
        query = sa.select(models.Tasks)
        tasks = db.session.scalars(query).all()
        if __name__ == "__main__":
            for t in tasks:
                print(f"id: {t.id}, description: {t.description}, status: {t.status}")
        return tasks

def update_task(id, des):
    with app.app_context():
        query = sa.Update(models.Tasks).where(models.Tasks.id==id).values(description=des)
        db.session.execute(query)
        db.session.commit()

def mark_in_progress(id):
    with app.app_context():
        query = sa.Update(models.Tasks).where(models.Tasks.id==id).values(status='in progress')
        db.session.execute(query)
        db.session.commit()

def mark_done(id):
    with app.app_context():
        query = sa.Update(models.Tasks).where(models.Tasks.id==id).values(status='done')
        db.session.execute(query)
        db.session.commit()

def list_done():
    with app.app_context():
        query = sa.Select(models.Tasks).where(models.Tasks.status=='done')
        tasks = db.session.scalars(query).all()
        if __name__ == "__main__":
            for t in tasks:
                print(f"id: {t.id}, description: {t.description}, status: {t.status}")
        return tasks

def list_todo():
    with app.app_context():
        query = sa.Select(models.Tasks).where(models.Tasks.status=='to do')
        tasks = db.session.scalars(query).all()
        if __name__ == "__main__":
            for t in tasks:
                print(f"id: {t.id}, description: {t.description}, status: {t.status}")
        return tasks

    
def list_in_progress():
    with app.app_context():
        query = sa.Select(models.Tasks).where(models.Tasks.status=='in progress')
        tasks = db.session.scalars(query).all()
        if __name__ == "__main__":
            for t in tasks:
                print(f"id: {t.id}, description: {t.description}, status: {t.status}")
        return tasks
    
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

