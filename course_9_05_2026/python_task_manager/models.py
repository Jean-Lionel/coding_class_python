

class Task: 
    def __init__(self, id,name, done=False):
        self.id = id
        self.name = name
        self.done = done
        
class Employee:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        
class TaskEmployee:
    def __init__(self, task_id, employee_id):
        self.task_id = task_id
        self.employee_id = employee_id