def is_even(number):
    return number % 2 == 0


def main():
    number = int(input("Nhap mot so nguyen: "))
    if is_even(number):
        print(f"{number} la so chan.")
    else:
        print(f"{number} la so le.")


if __name__ == "__main__":
    main()

