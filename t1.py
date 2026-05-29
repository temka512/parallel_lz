import threading
import time
import random
import queue

running = True #стоп для потоков

class ProducerConsumer:
    def __init__(self):
        self.q = queue.Queue(maxsize=10)

    def producer(self):
        global running
        while running:
            if not self.q.full():
                item = random.randint(1, 100)
                self.q.put(item)
                print(f"Добавлено в очередь: {item}")
                time.sleep(0.5) #задержка

    def consumer(self):
        global running
        while running or not self.q.empty():
            if not self.q.empty():
                number = self.q.get()
                print(f"Обработано: {number}")
                self.q.task_done()
                time.sleep(0.5) #задержка


    def test(self):
        global running
        t1 = threading.Thread(target=self.producer)
        t2 = threading.Thread(target=self.consumer)
        t1.start()
        t2.start()
        time.sleep(5) #ограничение времени работы потоков
        running = False
        t1.join()
        t2.join()
