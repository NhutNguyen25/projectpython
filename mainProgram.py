
from MyFunction import tinhToan
a = [
    "********************************************",
    "********Chuong Trinh Hoc Thong Minh*********",
    "********************************************"
]

print(10*" "+ "+" + "-"*46 + "+")  
for i in a:
    print(10*" "+"| " + i + " |")  
print(10*" "+"+" + "-"*46 + "+") 
print()

bang_chon=tinhToan.chuoi(Menu)
# TinhToan.bang_chon(B)

D = [
    "Xin vui long chon :",
    "1. Xem lich",
    "2. Tính lương",
    "3. Xem lương",
    "4. Xem thong tin nhan vien",
    "5. Tinh diem cua hoc sinh",
    "6. Thoat chuong trinh"]
TinhToan.bang_chon(D)

if n == 1:
    thang = int(input("Mời bạn nhập tháng: "))
    if thang < 1 or thang > 12:
        thang = int(input("Nhập sai, mời bạn nhập lại tháng: "))
    print(f'Tháng {thang} có {tinhToan.ngaycuathang(thang)} ngày')
elif n == 2:
    sogio = int(input("Nhập vào số giờ làm: "))
    luong1gio = float(input("Lương 1 giờ: "))
    print(f'Lương của nhân viên là {tinhToan.tinhluong(sogio, luong1gio)}')
elif n==3:# Sắp xếp lương 
    tong_nv=int(input("Mời bạn nhập số lượng nhân viên muốn sắp xếp: "))
    while tong_nv <= 0:
       tong_nv=int(input("Mời bạn nhập số lượng nhân viên muốn sắp xếp: "))
    danh_sach_nv=TinhToan.nhap_luong_nhan_vien(tong_nv)
elif n == 4:
    name = input('Nhập tên nhân viên: ')
    a, b = check(name.split())
    print(f"Họ và tên đệm: {a}, Tên: {b}")
elif n == 5:
    n = int(input('Tổng số môn học cần tính điểm trung bình: '))
    listDiem = []
    listHeSo = []
    for i in range(1, n + 1):
        while True: 
            m = float(input(f'Điểm môn học {i}: '))
            if 0 <= m <= 10:
                listDiem.append(m)
                break

        while True:
            k = float(input(f'Nhập hệ số {i}: '))
            if k in [1, 1.5, 2, 2.5, 3]:
                listHeSo.append(k)
                break

    print(f"Điểm trung bình: {Dtb(listDiem, listHeSo):.2f}")
elif n == 6:
    print("Chương trình đã thoát.")
    