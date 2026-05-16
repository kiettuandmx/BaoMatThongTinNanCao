def uppercase_lines(lines):
    return [line.upper() for line in lines]


def main():
    print("Nhap cac dong van ban. De trong dong va nhan Enter de ket thuc.")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    for converted_line in uppercase_lines(lines):
        print(converted_line)


if __name__ == "__main__":
    main()

