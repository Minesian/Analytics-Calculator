def analyst():

    try:
        c = int(input("Number of elements: (Positive integer.) "))
    except ValueError:
        print("Invalid input.")
        return

    if c <= 0:
        print("Invalid number of elements. enter a positive integer.")
        return

    dataset = []

    for i in range(0, c):

        try:
            n = float(input(f"n{i + 1}: "))
        except ValueError:
            print("invalid input.")
            return

        dataset.append(n)

    sl = sorted(dataset)

    def mean():

        mean = sum(dataset) / c
        return mean

    def median():

        if c % 2 != 0:
            return sl[c // 2]

        else:
            return (sl[(c // 2) - 1] + sl[c // 2]) / 2

    def popvar():
        sqdif = []
        avg = sum(dataset) / c
        for i in dataset:
            pv = ((i - avg) ** 2)
            sqdif.append(pv)
        variance = sum(sqdif) / c
        return variance

    def ran():
        ran = sl[c - 1] - sl[0]
        return ran

    return f"""Sorted list: {sl}
Sum: {sum(dataset)}
Mean: {mean()}
Median: {median()}
Population variance: {popvar()}
Range: {ran()}
Lowest: {min(dataset)}
Highest: {max(dataset)}"""

#replay
running = True

while running:

    result = analyst()
    if result is not None:
        print(result)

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
