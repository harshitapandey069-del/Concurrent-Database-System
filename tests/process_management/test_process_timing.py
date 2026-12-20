from os_module.process_timing import get_process_execution_times
if __name__ == "__main__":

    timings = get_process_execution_times()

    print("Process Execution Times:\n")

    for item in timings:
        print(
            f"Process ID: {item['process_id']} | "
            f"Execution Time: {item['execution_time']} seconds"
        )