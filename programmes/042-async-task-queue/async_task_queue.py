"""Async task queue with limited workers, stdlib only."""
import asyncio
async def run_tasks(jobs,workers=2):
    sem=asyncio.Semaphore(workers); results=[None]*len(jobs)
    async def one(i,job):
        async with sem: results[i]=await job()
    await asyncio.gather(*(one(i,j) for i,j in enumerate(jobs)))
    return results
