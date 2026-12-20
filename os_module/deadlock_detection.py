
def detect_deadlock(available, allocation, request):

    process_count = len(allocation)
    resource_count = len(available)

    work = available.copy()
    finish = [False] * process_count

    while True:
        found = False

        for i in range(process_count):

            if not finish[i]:

                can_allocate = True

                for j in range(resource_count):

                    if request[i][j] > work[j]:
                        can_allocate = False
                        break

                if can_allocate:

                    for j in range(resource_count):
                        work[j] += allocation[i][j]

                    finish[i] = True
                    found = True

        if not found:
            break

    deadlocked_processes = []

    for i in range(process_count):
        if not finish[i]:
            deadlocked_processes.append(i)

    return deadlocked_processes
