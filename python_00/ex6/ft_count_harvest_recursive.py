def ft_count_harvest_recursive(a=-1, b=1):
    if (a == -1):
        a = int(input("Day until harvest: "))
        b = a
    if (a == 0):
        return
    ft_count_harvest_recursive(a - 1, b)
    print("Day", a)
    if (a == b):
        print("Harvest time!")
