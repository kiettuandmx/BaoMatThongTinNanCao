def first_and_last(items):
    if not items:
        raise ValueError("Tuple khong duoc rong.")
    return items[0], items[-1]


def parse_items(raw_text):
    return tuple(part.strip() for part in raw_text.split(",") if part.strip())


def main():
    raw_text = input("Nhap cac phan tu cua tuple, cach nhau boi dau phay: ")
    items = parse_items(raw_text)
    first_item, last_item = first_and_last(items)
    print(f"Phan tu dau tien: {first_item}")
    print(f"Phan tu cuoi cung: {last_item}")


if __name__ == "__main__":
    main()

