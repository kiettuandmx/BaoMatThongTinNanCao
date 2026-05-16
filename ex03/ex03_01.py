danh_sach = input("Nhap danh sach so nguyen, cach nhau boi dau phay: ").split(",")
tong = 0
for so in danh_sach:
    so = int(so)
    if so % 2 == 0:
        tong = tong + so
print("Tong cac so chan:", tong)
