# main.py
# Symulator wyprawy łazika po dwuwymiarowej planecie

import random
import time


class Rover:
    def __init__(self, name, x, y, energy):
        self.name = name
        self.x = x
        self.y = y
        self.energy = energy
        self.samples = 0
        self.distance = 0
        self.turns = 0
        self.alive = True

    def move(self, dx, dy):
        self.x += dx
        self.y += dy
        self.energy -= 5
        self.distance += abs(dx) + abs(dy)

    def status(self):
        print(f"\n📍 Pozycja: ({self.x}, {self.y})")
        print(f"⚡ Energia: {self.energy}")
        print(f"🪨 Zebrane próbki: {self.samples}")


def random_event(rover):
    events = [
        "burza",
        "znalezisko",
        "awaria",
        "spokoj",
        "stacja_energii"
    ]

    event = random.choice(events)

    print("\n🌍 Wydarzenie:")

    if event == "burza":
        loss = random.randint(5, 15)
        rover.energy -= loss
        print(f"⛈️ Burza piaskowa! Łazik traci {loss} energii.")

    elif event == "znalezisko":
        rover.samples += 1
        print("🪨 Odkryto cenną próbkę minerału!")

    elif event == "awaria":
        loss = random.randint(10, 20)
        rover.energy -= loss
        print(f"🔧 Awaria systemu! Strata {loss} energii.")

    elif event == "stacja_energii":
        gain = random.randint(10, 25)
        rover.energy += gain
        print(f"🔋 Znaleziono źródło energii! +{gain} energii.")

    else:
        print("😌 Spokojny etap podróży. Nic się nie wydarzyło.")

    if rover.energy <= 0:
        rover.alive = False
        rover.energy = 0


def report(rover):
    print("\n" + "=" * 40)
    print("📋 RAPORT KOŃCOWY WYPRAWY")
    print("=" * 40)

    print(f"🤖 Nazwa łazika: {rover.name}")
    print(f"📍 Ostatnia pozycja: ({rover.x}, {rover.y})")
    print(f"🛣️ Przebyta odległość: {rover.distance}")
    print(f"🪨 Zebrane próbki: {rover.samples}")
    print(f"🔄 Liczba tur: {rover.turns}")
    print(f"⚡ Pozostała energia: {rover.energy}")

    if rover.alive:
        print("✅ Misja zakończona sukcesem!")
    else:
        print("❌ Łazik przestał działać.")

    print("=" * 40)


def main():
    print("=" * 40)
    print("🚀 SYMULATOR WYPRAWY ŁAZIKA")
    print("=" * 40)

    name = input("Podaj nazwę łazika: ")

    try:
        start_x = int(input("Podaj początkowe X: "))
        start_y = int(input("Podaj początkowe Y: "))
        energy = int(input("Podaj początkową energię (50-150): "))
    except ValueError:
        print("❌ Błąd! Wpisz liczby całkowite.")
        return

    rover = Rover(name, start_x, start_y, energy)

    print("\n🌌 Rozpoczynam misję...")
    time.sleep(1)

    max_turns = 10

    while rover.alive and rover.turns < max_turns:
        rover.turns += 1

        print(f"\n===== TURA {rover.turns} =====")

        direction = random.choice(["N", "S", "E", "W"])

        if direction == "N":
            rover.move(0, 1)
            print("⬆️ Łazik poruszył się na północ.")

        elif direction == "S":
            rover.move(0, -1)
            print("⬇️ Łazik poruszył się na południe.")

        elif direction == "E":
            rover.move(1, 0)
            print("➡️ Łazik poruszył się na wschód.")

        elif direction == "W":
            rover.move(-1, 0)
            print("⬅️ Łazik poruszył się na zachód.")

        rover.status()

        random_event(rover)

        if rover.energy <= 0:
            rover.alive = False
            print("\n💥 Energia wyczerpana!")

        time.sleep(1)

    print("\n🏁 Koniec wyprawy!")
    report(rover)


if __name__ == "__main__":
    main()