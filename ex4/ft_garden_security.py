#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height: float = height if height >= 0 else 0
        self._age: int = age if age >= 0 else 0
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height
        print(f"({self.name}) Height updated: {self._height}cm.")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = age
        print(f"({self.name}) Age updated: {self._age} days.")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(
            f"{self.name}: "
            f"{self._height:.1f}cm, {self._age} days old"
        )

    def grow(self, growth: float = 1) -> None:
        self.set_height(self._height + growth)

    def age(self, growth: int = 1) -> None:
        self.set_age(self._age + growth)


def main() -> None:
    plant = Plant("Rose", 15.5, 10)
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    plant.show()
    plant.set_height(25)
    plant.set_age(30)
    plant.set_height(-25)
    plant.set_age(-30)
    print("Current state: ", end="")
    plant.show()


if __name__ == "__main__":
    main()
