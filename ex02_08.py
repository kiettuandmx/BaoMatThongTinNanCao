chuoi_nhi_phan = input("Nhap cac so nhi phan 4 chu so, cach nhau boi dau phay: ")
danh_sach = chuoi_nhi_phan.split(",")
ket_qua = []

for so in danh_sach:
    so = so.strip()
    if int(so, 2) % 5 == 0:
        ket_qua.append(so)

print(",".join(ket_qua))
