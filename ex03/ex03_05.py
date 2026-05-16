def count_occurrences(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def parse_items(raw_text):
    return [part.strip() for part in raw_text.split(",") if part.strip()]


def main():
    raw_text = input("Nhap cac phan tu cua list, cach nhau boi dau phay: ")
    items = parse_items(raw_text)
    print(count_occurrences(items))


if __name__ == "__main__":
    main()

