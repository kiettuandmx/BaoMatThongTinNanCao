X = int(input("Nhap X: "))
Y = int(input("Nhap Y: "))

danh_sach = []
for i in range(X):
    hang = []
    for j in range(Y):
        hang.append(i * j)
    danh_sach.append(hang)

print(danh_sach)
