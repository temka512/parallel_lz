from t1 import ProducerConsumer
from t2 import MonteCarloPi
from t3 import AsyncEventCatch

if __name__ == "__main__":
    print("=================== Задание 1 ===================")
    task1_obj = ProducerConsumer()
    task1_obj.test()
    
    print("=================== Задание 2 ===================")
    task2_obj = MonteCarloPi(points=200000, processes=4)
    task2_obj.calculate()
    
    print("=================== Задание 3 ===================")
    task3_obj = AsyncEventCatch()
    task3_obj.test()
    