# Tao danh sach rong de luu ket qua
j = []

# Tim cac so chia het cho 7 va khong chia het cho 5
for i in range(2000, 3201):
    if (i % 7 == 0) and (i % 5 != 0):
        j.append(str(i))

# In cac so tren mot dong, ngan cach bang dau phay
print(','.join(j))
