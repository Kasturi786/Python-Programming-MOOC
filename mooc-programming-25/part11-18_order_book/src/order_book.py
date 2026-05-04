# Write your solution here:
class Task:
    count = 0
    def __init__(self, description: str, programmer: str, workload: int):
        self.description = description
        self.programmer = programmer
        self.workload = workload
        self.__finished = False
        Task.count += 1
        self.__id = Task.count
    
    @property    
    def id(self):
        return self.__id

    def is_finished(self):
        return self.__finished

    def mark_finished(self):
        self.__finished = True

    def __repr__(self):
        return f"{self.__id}: {self.description} ({self.workload} hours), programmer {self.programmer} {"FINISHED" if self.is_finished() else "NOT FINISHED"}"

class OrderBook:
    def __init__(self):
        self.__tasks = []
    
    def add_order(self, description: str, programmer: str, workload: int):
        self.__tasks.append(Task(description, programmer, workload))
    
    def all_orders(self):
        return self.__tasks
    
    def programmers(self):
        return sorted(set([task.programmer for task in self.__tasks]))

    def mark_finished(self, id: int):
        id_found = False
        for task in self.__tasks:
            if task.id == id:
                id_found = True
                task.mark_finished()
        if not id_found:
            raise ValueError(f"There is no task with the given id {id}")
    
    def finished_orders(self):
        return [task for task in self.__tasks if task.is_finished()]
    
    def unfinished_orders(self):
        return [task for task in self.__tasks if not task.is_finished()]
    
    def status_of_programmer(self, programmer: str):
        finished_tasks = 0
        finished_hours = 0
        unfinished_tasks = 0
        unfinished_hours = 0
        found_programmer = False
        for task in self.finished_orders():
            if task.programmer == programmer:
                found_programmer = True
                finished_tasks += 1
                finished_hours += task.workload

        for task in self.unfinished_orders():
            if task.programmer == programmer:
                found_programmer = True
                unfinished_tasks += 1
                unfinished_hours += task.workload
        
        if not found_programmer:
            raise ValueError(f"There is no programmer with the given name {programmer}")
        
        return finished_tasks,unfinished_tasks,finished_hours,unfinished_hours



    
if __name__== "__main__":
    orders = OrderBook()
    orders.add_order("program webstore", "Adele", 10)
    orders.add_order("program mobile app for workload accounting", "Adele", 25)
    orders.add_order("program app for practising mathematics", "Adele", 100)
    orders.add_order("program the next facebook", "Eric", 1000)

    orders.mark_finished(1)
    orders.mark_finished(2)

    status = orders.status_of_programmer("Adele")
    print(status)

