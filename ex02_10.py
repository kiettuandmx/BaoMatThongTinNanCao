def reverse_text(text):
    return text[::-1]


def main():
    text = input("Nhap chuoi can dao nguoc: ")
    print(f"Chuoi dao nguoc: {reverse_text(text)}")


if __name__ == "__main__":
    main()

