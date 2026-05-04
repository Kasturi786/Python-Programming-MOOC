# Write your solution here
# If you use the classes made in the previous exercise, copy them here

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



class OrderBookApplication:
    def __init__(self):
        self.__orderbook = OrderBook()

    def help(self):
        print("commands:"+"\n"+
        "0 exit\n"+
        "1 add order\n"+
        "2 list finished tasks\n"+
        "3 list unfinished tasks\n"+
        "4 mark task as finished\n"+
        "5 programmers\n"+
        "6 status of programmer")
    
    def execute(self):
        self.help()
        while True:
            print("")
            command = input("command: ")
            if command == "0":
                break
            elif command == "1":
                try:
                    description = input("description: ")
                    programmer_and_workload = input("programmer and workload estimate: ")
                    programmer_and_workload_arr = programmer_and_workload.split(" ")
                    programmer = programmer_and_workload_arr[0]
                    workload = int(programmer_and_workload_arr[1])
                    self.__orderbook.add_order(description,programmer,workload)
                    print("added!")
                except (IndexError,ValueError,TypeError) :
                    print("erroneous input")

            elif command == "2":
                finished_tasks = self.__orderbook.finished_orders()
                if len(finished_tasks) == 0:
                    print("no finished tasks")
                else:
                    for task in finished_tasks:
                        print(task)

            elif command == "3":
                unfinished_tasks = self.__orderbook.unfinished_orders()
                if len(unfinished_tasks) == 0:
                    print("no unfinished tasks")
                else:
                    for task in unfinished_tasks:
                        print(task)

            elif command == "4":
                try:
                    id = int(input("id: "))
                    self.__orderbook.mark_finished(id)
                    print("marked as finished")
                except ValueError as e:
                    print("erroneous input")
                    #print(e)

            elif command == "5":
                for programmer in self.__orderbook.programmers():
                    print(programmer)

            elif command == "6":
                try:
                    programmer = input("programmer: ")
                    finished_tasks,unfinished_tasks,finished_hours,unfinished_hours = self.__orderbook.status_of_programmer(programmer)
                    print(f"tasks: finished {finished_tasks} not finished {unfinished_tasks}, hours: done {finished_hours} scheduled {unfinished_hours}")
                except ValueError:
                    print("erroneous input")



app = OrderBookApplication()
app.execute()
