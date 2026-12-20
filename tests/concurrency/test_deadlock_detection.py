
from os_module.deadlock_detection import detect_deadlock


if __name__ == "__main__":

    available = [0, 0]

    allocation = [
        [1, 0],
        [0, 1]
    ]

    request = [
        [0, 1],
        [1, 0]
    ]

    deadlocked = detect_deadlock(
        available,
        allocation,
        request
    )

    if deadlocked:
        print("Deadlock Detected!")
        print("Deadlocked Process IDs:", deadlocked)

    else:
        print("No Deadlock Detected!")
