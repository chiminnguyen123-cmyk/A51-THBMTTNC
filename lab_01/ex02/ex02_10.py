# Ham dao nguoc chuoi
def dao_nguoc_chuoi(chuoi):
    return chuoi[::-1]

# Nhap chuoi va in ket qua
input_string = input("Mời nhập chuỗi cần đảo ngược: ")
print("Chuỗi đảo ngược là:", dao_nguoc_chuoi(input_string))
