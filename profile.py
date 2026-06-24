import psutil
import os

def memory_usage():

    process = psutil.Process(
        os.getpid()
    )

    memory = (
        process.memory_info().rss
        / 1024
        / 1024
    )

    return round(memory, 2)