def filtered_numbers(start=2000, end=3200):
    return [number for number in range(start, end + 1) if number % 7 == 0 and number % 5 != 0]


def main():
    print(",".join(str(number) for number in filtered_numbers()))


if __name__ == "__main__":
    main()

