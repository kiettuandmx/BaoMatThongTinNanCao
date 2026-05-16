PI = 3.14


def circle_area(radius):
    return PI * radius * radius


def main():
    radius = float(input("Nhap ban kinh hinh tron: "))
    print(f"Dien tich hinh tron la: {circle_area(radius):.2f}")


if __name__ == "__main__":
    main()

