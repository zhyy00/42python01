#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.__height: float = None
        self.__age: int = None

        self.set_height(height)
        self.set_age(age)

    def set_height(self, height: float) -> None:
        if (height >= 0):
            if not self.get_height():
                self.__height = height
            else:
                self.__height = height
                print(f"({self.name}) Height updated to {self.__height}cm.")
        else:
            print("Negative height rejected.")

    def set_age(self, age: int) -> None:
        if (age >= 0):
            if not self.get_age():
                self.__age = age
            else:
                self.__age = age
                print(f"({self.name}) Age updated to {self.__age} days.")
        else:
            print("Negative age rejected.")

    def get_height(self) -> float:
        return self.__height

    def get_age(self) -> int:
        return self.__age

    def show(self) -> None:
        print(
            f"{self.name}: "
            f"{self.get_height():.1f}cm, {self.get_age()} days old"
        )

    def grow(self, growth: float = 1) -> None:
        self.__height += growth

    def age(self, growth: int = 1) -> None:
        self.__age += growth


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(name, height, age)
        self.color = color
        self.bloom: bool = False

    def bloom(self):
        self.bloom = True

    def show(self):
        super().show(self)
        print(f" Color: {self.color}")
        if not self.bloom:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully")


class Tree(Plant):
    def __init__(
        self, name: str,
        height: float,
        age: int,
        trunk_diameter: float
    ):
        super().__init__(name, height, age)
        self.__trunk_diameter: float = None

        self.set_trunk_diameter(trunk_diameter)

    def set_trunk_diameter(self, trunk_diameter: float) -> None:
        if (trunk_diameter >= 0):
            if not self.get_height():
                self.__height = trunk_diameter
            else:
                self.__height = trunk_diameter
                print(
                    f"({self.name}) Trunk diameter updated to"
                    f"{self.__trunk_diameter}cm."
                )
        else:
            print("Negative trunk diameter rejected.")

    def get_trunk_diameter(self):
        return self.__trunk_diameter

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.__height:.1f}cm long and "
            f"{self.__trunk_diameter:.1f} wide."
        )

    def show(self):
        super().show(self)
        print(f" Trunk diameter: {self.__trunk_diameter}")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: dict
    ):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


def main() -> None:
    pass


if __name__ == "__main__":
    main()
