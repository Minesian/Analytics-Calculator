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

    def mean():

        mean = sum(list) / c
        print(f"Mean: {mean}")

    mean()

analyst()
