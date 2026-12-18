def analyst():

    try:
        c = int(input("Number of elements: (Positive integer.) "))
    except ValueError:
        print("Invalid input.")
        return

    if c <= 0:
        print("Invalid number of elements. enter a positive integer.")
        return

    list = []
    
    for i in range(0, c):

        try:
            n = float(input(f"n{i + 1}: "))
        except ValueError:
            print("invalid input.")

        list.append(n)

    sl = sorted(list)
    print(f"Sorted list: {sl}")

    def mean():

        mean = sum(list) / c
        print(f"Mean: {mean}")

    mean()

    def median():
        mid = c // 2
        if n % 2 != 0:
            print(f"Median: {sl[mid]}")

        else:
            print(f"Medians: {sl[mid - 1]}, {sl[mid]}")            

    median()

    def ran():
        range = sl[c - 1] - sl[0]
        print(f"Range: {range}")

    ran()
    
    def lims():

        mini = sl[0]
        maxi = sl[c - 1]
        print(f"Smallest number: {mini}")
        print(f"Highest number: {maxi}")

    lims()
    
#replay
running = True

while running:

    analyst()

    while True:

        redo = input("Replay? (y/n): ").lower()

        if redo == "y":
            break

        elif redo == "n":
            print("Done.")
            running = False
            break

        else:
            print("Invalid input. Enter 'y' or 'n'.")

