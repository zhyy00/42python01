#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self._age = age

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: "
            f"{self.height:.1f}cm, {self._age} days old"
        )

    def grow(self, growth: float = 1) -> None:
        self.height += growth

    def age(self, growth: int = 1) -> None:
        self._age += growth


def create_plants(plant_list: list[dict]) -> list[Plant]:
    plants = []
    for p in plant_list:
        new_plant = Plant(p["name"], p["height"], p["age"])
        plants.append(new_plant)
    return plants


def main() -> None:
    plants = create_plants([
        {"name": "Rose", "height": 89, "age": 10},
        {"name": "Orchid", "height": 61, "age": 83},
        {"name": "Coconut", "height": 16, "age": 569},
        {"name": "Orange", "height": 48, "age": 896},
        {"name": "Monster", "height": 960, "age": 456},
        {"name": "Coffee", "height": 15, "age": 78},
        {"name": "Killer", "height": 5560, "age": 1000},
    ])
    print("=== Plant Factory Output ===")
    for p in plants:
        print("Created: ", end="")
        p.show()


if __name__ == "__main__":
    main()
