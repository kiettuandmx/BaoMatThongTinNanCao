danh_sach = []
for i in range(2000, 3201):
    if i % 7 == 0 and i % 5 != 0:
        danh_sach.append(str(i))
print(",".join(danh_sach))
