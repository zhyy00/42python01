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


def main() -> None:
    plants = [
        Plant("Rose", 10, 30)
    ]

    print("=== Garden Plant Growth ===")
    plants[0].show()
    start = plants[0].height
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        plants[0].age()
        plants[0].grow()
        plants[0].show()
    print(f"Growth this week: {plants[0].height - start:.1f}cm")


if __name__ == "__main__":
    main()
