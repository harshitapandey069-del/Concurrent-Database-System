from os_module.process_summary import get_process_summary
if __name__ == "__main__":

    processes = get_process_summary()

    for process in processes:
        print(process)