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


def create_plants(plant_list: list[dict]) -> list[Plant]:
    plants = []
    for p in plant_list:
        new_plant = Plant(p["name"], p["height"], p["age"])
        plants.append(new_plant)
    return plants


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
