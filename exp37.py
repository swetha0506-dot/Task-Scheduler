import heapq
from collections import Counter, deque
import time


# -----------------------------
# Minimum Time Scheduler
# -----------------------------
def least_interval(tasks, cooldown):

    task_count = Counter(tasks)
    max_heap = [-cnt for cnt in task_count.values()]
    heapq.heapify(max_heap)

    queue = deque()
    time_elapsed = 0

    while max_heap or queue:

        time_elapsed += 1

        if max_heap:
            cnt = 1 + heapq.heappop(max_heap)

            if cnt != 0:
                queue.append((cnt, time_elapsed + cooldown))

        if queue and queue[0][1] == time_elapsed:
            heapq.heappush(max_heap, queue.popleft()[0])

    return time_elapsed


# -----------------------------
# Real-Time Execution Simulation
# -----------------------------
def simulate_execution(tasks, cooldown):

    print("\nExecution Timeline:\n")

    timeline = []
    last_exec = {}
    time_step = 0

    for task in tasks:

        while task in last_exec and time_step - last_exec[task] <= cooldown:
            timeline.append("Idle")
            print(f"Time {time_step}: Idle")
            time_step += 1

        timeline.append(task)
        print(f"Time {time_step}: Execute {task}")

        last_exec[task] = time_step
        time_step += 1

    print("\nTotal Time:", time_step)


# -----------------------------
# Multi-core Simulation
# -----------------------------
def multicore_scheduler(tasks, cores):

    print("\nMulti-Core Execution\n")

    queue = deque(tasks)
    time_step = 0

    while queue:

        print(f"\nTime {time_step}")

        for core in range(cores):

            if queue:
                task = queue.popleft()
                print(f"Core {core}: Task {task}")
            else:
                print(f"Core {core}: Idle")

        time_step += 1


# -----------------------------
# MAIN MENU
# -----------------------------
tasks = list(input("Enter tasks (ex: A A A B B C): ").split())
cooldown = int(input("Enter cooldown time: "))

while True:

    print("\n1 Minimum Time Calculation")
    print("2 Real-Time Execution")
    print("3 Multi-Core Simulation")
    print("4 Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        result = least_interval(tasks, cooldown)
        print("Minimum time required:", result)

    elif choice == "2":

        simulate_execution(tasks, cooldown)

    elif choice == "3":

        cores = int(input("Enter number of CPU cores: "))
        multicore_scheduler(tasks, cores)

    elif choice == "4":
        break