tinhToan.menu()
#EX1
def ngaycuathang(thang):
    if thang in (1, 3, 5, 7, 8, 10, 12):
        return 31
    elif thang in (4, 6, 9, 11):
        return 30
    elif thang == 2:
        nam = int(input("Nhập vào năm: "))
        if (nam % 4 == 0 and nam % 100 != 0) or (nam % 400 == 0):
            return 29
        else:
            return 28
    else:
        return False
#EX2
def tinhluong(sogiolam,luong1gio):
    if sogiolam > 0:
        if sogiolam > 40:
            lamthem = sogiolam -40
            luonglamthem = lamthem * luong1gio * 1.5
            luongTong = 40 * luong1gio * luonglamthem
            return luongTong
        else:
            luongTong = sogiolam * luong1gio  
            return luongTong  
    else:
        return 0     


#EX3
def salaryList(soluongnhanvien):
    dsluong = []
    for i in range(1, soluongnhanvien + 1):  # vd 3: 1, 2, 3
        luongnhanvien = float(input(f"Nhập số lương của nhân viên {i}: "))
        dsluong.append(luongnhanvien)

    for i in range(len(dsluong)):
        for j in range(i + 1, len(dsluong)):
            if dsluong[i] > dsluong[j]:
                tmp = dsluong[i]
                dsluong[i] = dsluong[j]
                dsluong[j] = tmp

    return dsluong

#EX4
def Thong_tin(chuoi):
    in_hoa = chuoi.title()
    in_ra = []
    s = ""
    for i in range(len(in_hoa)):
        if in_hoa[i] != " ":
            s += in_hoa[i]
        else:
            in_ra.append(s)
            s = ""
    in_ra.append(s)

    ho_va_ten_lot = " ".join(in_ra[:-1])
    print(f"Họ và tên lót của nhân viên là: {ho_va_ten_lot}")
    print(f"Tên của nhân viên là: {in_ra[-1]}")
    print(f"Họ và tên của nhân viên là: {in_hoa}")
    
#EX5
def Dtb(diem, heso):
    Tong = dem = 0
    for i in range(len(diem)):
        Tong += diem[i] * heso[i] 
        dem += heso[i]
    Tong = Tong / dem 
    return Tong

n = int(input('Tổng số môn học cần tính điểm trung bình: '))
listDiem = []
listHeSo = []
dem = 0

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


for j in listHeSo:
    dem += j

print(f'''Số môn học: {n}
Tổng hệ số môn học: {dem}
Điểm trung bình của 2 môn học: {Dtb(listDiem, listHeSo):.0f}''')



# Hàm menu
def chuoi(ki_tu):
    c = 70
    left_side = "=" * ((c - len(ki_tu)) // 2)
    right_side = "=" * ((c - len(ki_tu) + 1) // 2)
    print(left_side + ki_tu + right_side)



# Hàm kẻ khung cho menu  
def bang_chon(ds):
    print("+" + "-" * 72 + "+")
    for i in ds :
        print("| " +i + " " * (72 - len(i) - 1) + "|")
    print("+" + "-" * 72 + "+")