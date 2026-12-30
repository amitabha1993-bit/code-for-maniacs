import asyncio
from async_task_queue import run_tasks
def test_main():
    async def make(n):
        await asyncio.sleep(0); return n*2
    assert asyncio.run(run_tasks([lambda:make(1),lambda:make(2)]))==[2,4]
