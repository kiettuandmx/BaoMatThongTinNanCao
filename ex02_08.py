def filter_binary_divisible_by_five(binary_values):
    valid_values = []
    for value in binary_values:
        cleaned_value = value.strip()
        if cleaned_value and int(cleaned_value, 2) % 5 == 0:
            valid_values.append(cleaned_value)
    return valid_values


def main():
    raw_values = input("Nhap cac so nhi phan 4 chu so, cach nhau boi dau phay: ")
    binary_values = raw_values.split(",")
    print(",".join(filter_binary_divisible_by_five(binary_values)))


if __name__ == "__main__":
    main()

