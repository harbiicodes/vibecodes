def addition_table(rows, columns):
    print(f"{rows} X {columns} Addition Table")
    for i in range(1, rows + 1):
        for j in range(1, columns + 1):
            if i == 1:
                value = j
            elif j == 1:
                value = i
            else:
                value = i + j
            print(f"{value:<4}", end="")
        print()


if __name__ == "__main__":
    rows = int(input("Input number of rows: "))
    columns = int(input("Input number of columns: "))
    addition_table(rows, columns)