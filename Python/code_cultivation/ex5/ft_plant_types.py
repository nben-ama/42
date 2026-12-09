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

    def show(self) -> None:
        print(
            self._name, ": ", round(self._height, 1),
            "cm, ", self._days, " days old", sep="")


class Flower(Plant):
    def __init__(
            self, name: str, height: float, days: int, color: str) -> None:
        super().__init__(name, height, days)
        self.color = color
        self._is_blooming = False

    def bloom(self) -> None:
        self._is_blooming = True

    def show(self) -> None:
        super().show()
        print("Color: ", self.color, sep="")
        if not self._is_blooming:
            print(self._name, " has not bloomed yet")
        else:
            print(self._name, " is blooming beautifully!")


class Tree(Plant):
    def __init__(
            self, name: str, height: float, days: int, trunk_diameter: float
            ) -> None:
        super().__init__(name, height, days)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
            "Tree ", self._name, " now produces a shade of ",
            self._height, "cm long and ", self.trunk_diameter,
            "cm wide.", sep="")

    def show(self) -> None:
        super().show()
        print("Trunk diameter: ", self.trunk_diameter, "cm", sep="")


class Vegetable(Plant):
    def __init__(
            self, name: str, height: float, days: int, harvest_season: str
            ) -> None:
        super().__init__(name, height, days)
        self.harvest_season = harvest_season
        self.nutritional_value: float = 0

    def grow(self) -> None:
        self._height += 2.1
        self.nutritional_value += 0.5

    def age(self) -> None:
        self._days += 1
        self.nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print("Harvest season: ", self.harvest_season, sep="")
        print("Nutritional value: ", self.nutritional_value, sep="")


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower ===")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print("=== Tree ===")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("=== Vegetable ===")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()


if __name__ == "__main__":
    main()
