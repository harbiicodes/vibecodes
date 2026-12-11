import csv
import json
from abc import ABC, abstractmethod

class Exporter(ABC):
    @abstractmethod
    def export(self, data): pass


class CSVExporter(Exporter):
    def export(self, data):
        filename = "students.csv"
        with open(filename, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["name", "score"])
            writer.writeheader()
            writer.writerows(data)

        print(f"\n\tData exported to {filename} (CSV format):")
        print("\t\t name,score")
        for row in data:
            print(f"\t\t {row['name']},{row['score']}")


class JSONExporter(Exporter):
    def export(self, data):
        filename = "students.json"
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

        print(f"\n\tData exported to {filename} (JSON format):")
        for line in json.dumps(data, indent=4).splitlines():
            print(f"\t\t {line}")


if __name__ == "__main__":

    menu = {
        "1": CSVExporter,
        "2": JSONExporter
    }

    print("\n\tOOP Pillar #2 ABSTRACTION")
    print("\n\tFILE EXPORTER")

    while True:
        try:
            count = int(input("\n\tHow many records to enter? "))
            if count <= 0:
                print("\tNumber must be positive. Try again.")
                continue
            break
        except ValueError:
            print("\tPlease enter a valid number.")

    data = []
    for i in range(1, count + 1):
        print(f"\n\tRecord #{i}")
        name = input("\t Student Name: ").strip()
        while True:
            try:
                score = float(input("\t Score: "))
                break
            except ValueError:
                print("\tPlease enter a valid score.")
        data.append({"name": name, "score": score})

    while True:
        print("\n\tEXPORT MENU")
        print("\n\t1. Export to CSV")
        print("\n\t2. Export to JSON")
        print("\n\t0. Exit")
        choice = input("\tSelect Export Format: ").strip()

        if choice == "0":
            print("\n\tGoodbye!")
            break

        exporter_class = menu.get(choice)

        if exporter_class is None:
            print("\n\tInvalid choice. Please try again.")
            continue

        exporter = exporter_class()
        exporter.export(data)
