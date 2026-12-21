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

    def sm():
        return f"Sum: {sum(dataset)}"
    

    def srt():
        return f"Sorted list: {sl}"
    srt()

    def mean():

        mean = sum(dataset) / c
        return f"Mean: {mean}"

    mean() 

    def median():

        if n % 2 != 0:
            return f"Median: {sl[c // 2]}"

        else:
            return f"Medians: {sl[c // 2] - 1}, {sl[c // 2]}"
        
    median()

    def popvar():
        sqdif = []
        for i in range(0, c):
            pv = ((dataset[i] - (sum(dataset) / c)) ** 2) / c
            sqdif.append(pv)
        pv = sum(sqdif)
        return f"Population variance: {pv}"

    def ran():
        ran = sl[c - 1] - sl[0]
        return f"Range: {ran}"
    ran()

    def lims():

        mini = sl[0]
        maxi = sl[c - 1]
        return f"""Lowest: {mini}
Highest: {maxi}"""

    return f"""{srt()}
{sm()}
{mean()}
{median()}
{popvar()}
{ran()}
{lims()}"""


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
