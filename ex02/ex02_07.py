dong = []
print("Nhap cac dong van ban. De trong dong va nhan Enter de ket thuc.")
while True:
    chuoi = input()
    if chuoi == "":
        break
    dong.append(chuoi.upper())

for item in dong:
    print(item)
