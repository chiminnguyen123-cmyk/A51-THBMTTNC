# Dao nguoc cac phan tu cua danh sach
def dao_nguoc_list(lst):
    return lst[::-1]

# Nhap danh sach tu nguoi dung
input_list = input("Nhập danh sách các số, cách nhau bằng dấu phẩy: ")
numbers = list(map(int, input_list.split(',')))

# Su dung ham va in ket qua
list_dao_nguoc = dao_nguoc_list(numbers)
print("List sau khi đảo ngược:", list_dao_nguoc)
