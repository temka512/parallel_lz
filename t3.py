import asyncio
import random

class AsyncEventCatch:
    def __init__(self):
        self.event_catch = False #стоп

    async def wait(self):
        print("Ожидаем внешнее событие")
        wait_time = random.randint(2, 4) #имитируем отлов события
        await asyncio.sleep(wait_time)
        self.event_catch = True
        print(f"Пришло внешнее событие. Время ожидания: {wait_time} сек")

    async def background_work(self):
        for i in range(5):
            if self.event_catch:
                break
            print(f"Ждём событие")
            await asyncio.sleep(0.8)

    async def run_async_program(self):
        self.event_catch = False
        task1 = asyncio.create_task(self.wait())
        task2 = asyncio.create_task(self.background_work())
        await task1
        await task2

    def test(self):
        asyncio.run(self.run_async_program())