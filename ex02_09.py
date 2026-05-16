so = int(input("Nhap mot so nguyen: "))
kiem_tra = True

if so < 2:
    kiem_tra = False
else:
    for i in range(2, so):
        if so % i == 0:
            kiem_tra = False
            break

if kiem_tra:
    print(so, "la so nguyen to.")
else:
    print(so, "khong phai la so nguyen to.")
