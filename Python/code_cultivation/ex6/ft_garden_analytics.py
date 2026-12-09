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
        self._stats = self._Stats()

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

    @staticmethod
    def is_age_older(days: int) -> bool:
        if days > 365:
            return True
        else:
            return False

    @classmethod
    def init_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    class _Stats:
        def __init__(self) -> None:
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self, plant_name: str, show_shade: bool = False) -> None:
            print("[statistics for ", plant_name, "]", sep="")
            print(
                "Stats: ", self._grow_calls, " grow, ",
                self._age_calls, " age, ", self._show_calls, " show", sep="")

    def grow(self) -> None:
        self._stats.record_grow()

    def age(self) -> None:
        self._stats.record_age()

    def show(self) -> None:
        self._stats.record_show()
        print(
            self._name, ": ", round(self._height, 1),
            "cm, ", self._days, " days old", sep="")

    def show_extra_stats(self) -> None:
        pass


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
        self._shade_calls: int = 0

    def produce_shade(self) -> None:
        self._shade_calls += 1
        print(
            "Tree ", self._name, " now produces a shade of ",
            self._height, "cm long and ", self.trunk_diameter,
            "cm wide.", sep="")

    def show(self) -> None:
        super().show()
        print("Trunk diameter: ", self.trunk_diameter, "cm", sep="")

    def show_extra_stats(self) -> None:
        print(self._shade_calls, " shade", sep="")


class Vegetable(Plant):
    def __init__(
            self, name: str, height: float, days: int, harvest_season: str
            ) -> None:
        super().__init__(name, height, days)
        self.harvest_season = harvest_season
        self.nutritional_value: float = 0

    def grow(self) -> None:
        super().grow()
        self._height += 2.1
        self.nutritional_value += 0.5

    def age(self) -> None:
        super().grow()
        self._days += 1
        self.nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print("Harvest season: ", self.harvest_season, sep="")
        print("Nutritional value: ", self.nutritional_value, sep="")


class Seed(Flower):
    def __init__(
            self, name: str, height: float, days: int, color: str) -> None:
        super().__init__(name, height, days, color)
        self._seeds: int = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42

    def show(self) -> None:
        super().show()
        print("Seeds: ", self._seeds, sep="")


def display_plant_stats(plant: Plant) -> None:
    plant._stats.display(plant._name)
    plant.show_extra_stats()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old ===")
    print("Is 30 days more than a year? -> ", Plant.is_age_older(30), sep="")
    print("Is 400 days more than a year? -> ", Plant.is_age_older(400), sep="")

    print("\n=== Flower ===")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_plant_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose._height += 8.0
    rose.grow()
    rose.bloom()
    rose.show()
    display_plant_stats(rose)

    print("\n=== Tree ===")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_plant_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_plant_stats(oak)

    print("\n=== Seed ===")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    display_plant_stats(sunflower)
    print("[make sunflower grow, age and bloom]")
    sunflower._height += 30.0
    sunflower.grow()
    sunflower._days += 20
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_plant_stats(sunflower)

    print("\n=== Anonymous ===")
    anon = Plant.init_anonymous()
    anon.show()
    display_plant_stats(anon)


if __name__ == "__main__":
    main()
