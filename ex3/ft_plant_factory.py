#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self._age = age

    def show(self) -> None:
        print(
            f"{self.name}: "
            f"{self.height:.1f}cm, {self._age} days old"
        )

    def grow(self, growth: float = 1) -> None:
        self.height += growth

    def age(self, growth: int = 1) -> None:
        self._age += growth


def main() -> None:
    plants = [
        Plant("Rose", 89, 10),
        Plant("Orchid", 61, 83),
        Plant("Coconut", 16, 569),
        Plant("Orange", 48, 896),
        Plant("Monster", 960, 456),
        Plant("Coffee", 15, 78),
        Plant("Killer", 5560, 1000),
    ]
    print("=== Plant Factory Output ===")
    for p in plants:
        print("Created: ", end="")
        p.show()


if __name__ == "__main__":
    main()
