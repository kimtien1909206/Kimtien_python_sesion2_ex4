age = int(input("Mời nhập tuổi: "))
blood_pressure = int(input("Mời nhập vào huyết áp: "))
if blood_pressure < 0:
    print("Huyết áp ko hợp lệ")
blood_sugar = int(input("Nhập vào đường huyết: "))

if age < 75 and blood_pressure> 90 and blood_pressure < 150 and blood_sugar < 150:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT !!")
else:
    print("TỪ CHỐI PHẪU THUẬT") 