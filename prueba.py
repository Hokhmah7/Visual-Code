from multiprocessing import Process
import os
import random
import math

def stress_task():
    """Perform CPU-intensive calculations in an infinite loop."""
    while True:

        size = 10000
        data = [random.random() for _ in range(size)]
        result = 0
        for i in range(size):
            for j in range(size):
                result += math.sin(data[i]) * math.cos(data[j]) * random.random()

if __name__ == "__main__":

    num_processes = os.cpu_count() * 2
    processes = []
    
    print(f"Parent process: PID={os.getpid()}, Starting {num_processes} stress processes")

    for i in range(num_processes):
        try:
            p = Process(target=stress_task)
            processes.append(p)
            p.start()
            print(f"Started process: PID={p.pid}")
        except Exception as e:
            print(f"Failed to start process {i}: {e}")

    try:
        for p in processes:
            p.join()
    except KeyboardInterrupt:
        print("Terminating processes...")
        for p in processes:
            p.terminate()
            p.join()
        print("All processes terminated.")