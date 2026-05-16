def build_greeting(full_name, age):
    return f"Xin chao {full_name}! Ban {age} tuoi."


def main():
    full_name = input("Nhap ho ten: ").strip()
    age = input("Nhap tuoi: ").strip()
    print(build_greeting(full_name, age))


if __name__ == "__main__":
    main()

