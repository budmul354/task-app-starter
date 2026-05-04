from sqlalchemy.orm import Session
from models import Task

# TODO: implement create_task
def create_task(db: Session, title: str):
    pass

# TODO: implement get_tasks
def get_tasks(db: Session):
    pass

# TODO: implement delete_task
def delete_task(db: Session, task_id: int):
    pass