#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: "
            f"{self.height}cm, {self.age} days old"
        )


def main() -> None:
    plants = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
        Plant("Corpse flower", 300, 3650),
        Plant("Rafflesia", 150, 120)
    ]

    print("=== Garden Plan Registry ===")
    for plant in plants:
        plant.show()


if __name__ == "__main__":
    main()
