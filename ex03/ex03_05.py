danh_sach = input("Nhap cac phan tu cua list, cach nhau boi dau phay: ").split(",")
dictionary = {}
for phan_tu in danh_sach:
    phan_tu = phan_tu.strip()
    if phan_tu in dictionary:
        dictionary[phan_tu] = dictionary[phan_tu] + 1
    else:
        dictionary[phan_tu] = 1
print(dictionary)
