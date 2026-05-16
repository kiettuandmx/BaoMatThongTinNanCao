def reverse_list(items):
    return list(reversed(items))


def parse_items(raw_text):
    return [part.strip() for part in raw_text.split(",") if part.strip()]


def main():
    raw_text = input("Nhap danh sach phan tu, cach nhau boi dau phay: ")
    items = parse_items(raw_text)
    print(reverse_list(items))


if __name__ == "__main__":
    main()

