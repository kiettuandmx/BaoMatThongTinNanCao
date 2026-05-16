def remove_key(data, key):
    copied_data = dict(data)
    copied_data.pop(key, None)
    return copied_data


def parse_dictionary(raw_text):
    data = {}
    for pair in raw_text.split(","):
        if ":" not in pair:
            continue
        key, value = pair.split(":", 1)
        data[key.strip()] = value.strip()
    return data


def main():
    raw_text = input("Nhap dictionary theo dang key:value, cach nhau boi dau phay: ")
    key = input("Nhap key can xoa: ").strip()
    data = parse_dictionary(raw_text)
    print(remove_key(data, key))


if __name__ == "__main__":
    main()

