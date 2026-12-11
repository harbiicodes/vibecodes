def addition_table_5x5():
    print("5 X 5 Addition Table")
    for i in range(1, 6):
        for j in range(1, 6):
            if i == 1:
                value = j
            elif j == 1:
                value = i
            else:
                value = i + j
            print(f"{value:<4}", end="")
        print()


if __name__ == "__main__":
    addition_table_5x5()