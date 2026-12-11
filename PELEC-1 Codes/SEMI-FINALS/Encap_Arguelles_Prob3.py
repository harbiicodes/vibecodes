class Temperature:
    ABSOLUTE_ZERO = -273.15

    def __init__(self):
        self.__celsius = 0.0

    def set_celsius(self, value):
        if value < Temperature.ABSOLUTE_ZERO:
            print(f"\t Temperature cannot be below {Temperature.ABSOLUTE_ZERO}°C. "
                  f"You entered: {value}")
            return False

        self.__celsius = value
        print(f"\n\t\t Celsius set to {self.__celsius:,.2f}°C")
        return True

    def get_celsius(self):
        return self.__celsius

    def to_fahrenheit(self):
        return (self.__celsius * 9 / 5) + 32


if __name__ == "__main__":

    print("\n\n\t OOP Pillar #1 ENCAPSULATION")
    print("\n\t TEMPERATURE CONVERTER")

    temp = Temperature()

    while True:
        try:
            value = float(input("\n\tEnter Temperature in Celsius: "))
            if temp.set_celsius(value):
                break
        except ValueError:
            print("\tPlease enter valid temperature.")

    print("\n\t*** Temperature Information *")
    print("\t=============================")
    print(f"\t\tCelsius: {temp.get_celsius():,.2f}°C")
    print(f"\t\tFahrenheit: {temp.to_fahrenheit():,.2f}°F")
