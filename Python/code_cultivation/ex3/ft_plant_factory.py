#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def show(self) -> None:
        print(
            self.name, ": ", self.height, "cm, ",
            self.days, " days old", sep="")

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)

    def age(self) -> None:
        self.days += 1


def main() -> None:
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 365)
    cactus = Plant("Cactus", 5.0, 90)
    sunflower = Plant("Sunflower", 80.0, 45)
    fern = Plant("Fern", 15.0, 60)
    print("Created: ", sep="", end="")
    rose.show()
    print("Created: ", sep="", end="")
    oak.show()
    print("Created: ", sep="", end="")
    cactus.show()
    print("Created: ", sep="", end="")
    sunflower.show()
    print("Created: ", sep="", end="")
    fern.show()


if __name__ == "__main__":
    main()
