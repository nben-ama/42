#!/usr/bin/env python3


class Plant:
    name: str
    height: float
    days: int

    def show(self) -> None:
        print(
            self.name, ": ", self.height, "cm, ",
            self.days, " days old ", sep="")

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)

    def age(self) -> None:
        self.days += 1


def main() -> None:
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.days = 30
    initial_height = rose.height

    print("=== Garden Plant Growth ===")
    rose.show()

    for day in range(1, 7 + 1):
        print("=== Day", day, "===")
        rose.grow()
        rose.age()
        rose.show()
    final_height = round(rose.height - initial_height, 1)
    print("Growth this week: ", final_height, "cm", sep="")


if __name__ == "__main__":
    main()
