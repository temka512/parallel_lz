import multiprocessing
import random

def monte_carlo_worker(n, result_queue):
    inside = 0
    for _ in range(n):
        x, y = random.random(), random.random()
        if x*x + y*y <= 1:
            inside += 1
    result_queue.put(inside)

class MonteCarloPi:
    def __init__(self, points=100000, processes=4):
        self.total_points = points
        self.num_processes = processes

    def calculate(self):
        points_process = self.total_points // self.num_processes
        processes = []
        queues = []

        for _ in range(self.num_processes):
            q = multiprocessing.Queue()
            queues.append(q)
            
            p = multiprocessing.Process(target=monte_carlo_worker, args=(points_process, q))
            processes.append(p)
            p.start()

        total_inside = 0
        for i in range(self.num_processes):
            total_inside += queues[i].get()
            processes[i].join()

        #формула: число пи = 4 * (точки внутри / всего точек)
        pi = 4 * total_inside / (points_process * self.num_processes)
        print(f"Вычислено точек внутри круга: {total_inside} из {self.total_points}")
        print(f"Примерное значение числа пи = {pi}")