def is_prime(number):
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def main():
    number = int(input("Nhap mot so nguyen: "))
    if is_prime(number):
        print(f"{number} la so nguyen to.")
    else:
        print(f"{number} khong phai la so nguyen to.")


if __name__ == "__main__":
    main()

