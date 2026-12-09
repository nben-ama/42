#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self._name = name
        if height < 0:
            print(self._name, ": Error, height can't be negative", sep="")
            self._height = 0.0
        else:
            self._height = height
        if days < 0:
            print(self._name, ": Error, age can't be negative", sep="")
            self._days = 0
        else:
            self._days = days

    def get_height(self) -> float:
        return (self._height)

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print(self._name, ": Error, height can't be negative", sep="")
            print("Height update rejected")
        else:
            self._height = new_height
            print("Height updated: ", new_height, "cm", sep="")

    def get_age(self) -> int:
        return (self._days)

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(self._name, ": Error, age can't be negative", sep="")
            print("Age update rejected")
        else:
            self._days = new_age
            print("Age updated: ", new_age, " days", sep="")


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print(
        "Plant created: ", rose._name, ": ", rose.get_height(),
        "cm, ", rose.get_age(), " days old", sep="")
    print()
    rose.set_height(25.0)
    rose.set_age(30)
    print()
    rose.set_height(-5)
    rose.set_age(-10)
    print()
    print(
        "Current state: ", rose._name, ": ", rose.get_height(),
        "cm, ", rose.get_age(), " days old", sep="")


if __name__ == "__main__":
    main()
