def build_matrix(rows, columns):
    return [[row * column for column in range(columns)] for row in range(rows)]


def main():
    rows = int(input("Nhap X: "))
    columns = int(input("Nhap Y: "))
    print(build_matrix(rows, columns))


if __name__ == "__main__":
    main()

