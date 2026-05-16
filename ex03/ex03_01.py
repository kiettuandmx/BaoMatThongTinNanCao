def sum_even_numbers(numbers):
    return sum(number for number in numbers if number % 2 == 0)


def parse_numbers(raw_text):
    return [int(part.strip()) for part in raw_text.split(",") if part.strip()]


def main():
    raw_text = input("Nhap danh sach so nguyen, cach nhau boi dau phay: ")
    numbers = parse_numbers(raw_text)
    print(f"Tong cac so chan: {sum_even_numbers(numbers)}")


if __name__ == "__main__":
    main()

