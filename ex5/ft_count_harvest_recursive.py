def recur(i: int, days: int) -> None:
    if (i <= days):
        print(f"Day {i}")
        recur(i + 1, days)


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    recur(1, days)
    print("Harvest time!")
