from os_module.process_statistics import get_process_statistics
if __name__ == "__main__":

    statistics = get_process_statistics()

    print("Process Statistics:")

    for item in statistics:
        print(
            item["process_status"],
            ":",
            item["total"]
        )
        