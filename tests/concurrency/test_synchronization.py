import multiprocessing
from os_module.synchronization import create_mutex


def increment_counter(counter, lock):
    for _ in range(1000):
        with lock:
            counter.value += 1


if __name__ == "__main__":

    counter = multiprocessing.Value("i", 0)
    lock = create_mutex()
    processes = []

    for _ in range(3):
        process = multiprocessing.Process(
            target=increment_counter,
            args=(counter, lock)
        )
        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    print("Final Counter:", counter.value)