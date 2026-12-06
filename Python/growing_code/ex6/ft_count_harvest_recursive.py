def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    def count(current=1):
        if current > days:
            print("Harvest time!")
        else:
            print("Day", current)
            count(current + 1)
    count()  