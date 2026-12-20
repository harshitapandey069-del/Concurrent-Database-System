import multiprocessing


def create_process(target, args=()):
    process = multiprocessing.Process(
        target=target,
        args=args
    )
    return process


def start_process(process):
    process.start()


def wait_for_process(process):
    process.join()