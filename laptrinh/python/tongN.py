while True:
    try:
        n = int(input("Nhap so nguyen duong N: "))
        if n > 0:
            break
        print("N phai la so nguyen duong (> 0). Vui long nhap lai!")
    except ValueError:
        print("Gia tri khong hop le! Vui long nhap mot so nguyen duong.")

tong = n * (n + 1) // 2
loai = "chan" if tong % 2 == 0 else "le"

print(f"Tong tu 1 den {n} la: {tong}")
print(f"Tong {tong} la so {loai}.")
