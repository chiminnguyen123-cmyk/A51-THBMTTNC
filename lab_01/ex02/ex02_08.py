# Ham kiem tra so nhi phan co chia het cho 5 khong
def chia_het_cho_5(so_nhi_phan):
    # Chuyen so nhi phan sang so thap phan
    so_thap_phan = int(so_nhi_phan, 2)
    if so_thap_phan % 5 == 0:
        return True
    else:
        return False

# Nhap chuoi so nhi phan, ngan cach bang dau phay
chuoi_so_nhi_phan = input("Nhập chuỗi số nhị phân (phân tách bởi dấu phẩy): ")

# Tach chuoi va kiem tra so chia het cho 5
so_nhi_phan_list = chuoi_so_nhi_phan.split(',')
so_chia_het_cho_5 = [so.strip() for so in so_nhi_phan_list if chia_het_cho_5(so.strip())]

if len(so_chia_het_cho_5) > 0:
    ket_qua = ', '.join(so_chia_het_cho_5)
    print("Các số nhị phân chia hết cho 5 là:", ket_qua)
else:
    print("Không có số nhị phân nào chia hết cho 5 trong chuỗi đã nhập.")
