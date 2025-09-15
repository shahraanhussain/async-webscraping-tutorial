

# ##Normal Function
def add(a, b):
    return a + b

result = add(2, 3)  
print(f"add function output:{result}")  # 5

###########################################################################################
##Asynchronous Function
###########################################################################################
"""
A **coroutine** is a special type of function in Python that can **pause and resume** its execution.

* Normal functions: run from start → finish, no pause.
* Coroutines: can **yield control** at `await` points, let other tasks run, and then **resume** later.
"""
###########################################################################################
import asyncio

async def my_coroutine():
    
    print("Start")
    await asyncio.sleep(2)
    print("End")

coro = my_coroutine()
print(f"my_coroutine function output:{coro}")  # <coroutine object my_coroutine at ...>

#"Hey, you created this async task, but you never told me to actually run it."

""""
Because async functions need an event loop to run them.
The event loop is like a manager that keeps track of many async tasks and decides 
when each should run.

So if Python ran async functions immediately, it couldn’t manage them efficiently 
(like pausing at await and switching to another task).
"""


asyncio.run(my_coroutine())
