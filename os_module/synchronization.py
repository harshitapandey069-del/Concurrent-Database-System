import multiprocessing


def create_mutex():
    return multiprocessing.Lock()


def acquire_lock(lock):
    lock.acquire()


def release_lock(lock):
    lock.release()