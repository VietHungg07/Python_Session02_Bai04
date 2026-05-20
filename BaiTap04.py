print("-----Sàng lọc tiền phẫu thuật-----")

age = int(input("Nhập tuổi:"))
pystolic_blood_pressure = int(input("Nhập huyết áp:"))
blood_sugar = int(input("Nhập đường huyết: "))

#kiểm tra điều kiện nhập vào
if age < 0 or pystolic_blood_pressure < 0 or blood_sufgar < 0:
    print("Dữ liệu nhập vào không hợp lệ !")
else:
    if age >= 75:
        print("TỪ CHỐI PHẪU THUẬT")
    else:
        if pystolic_blood_pressure < 90 or pystolic_blood_pressure > 140:
             print("TỪ CHỐI PHẪU THUẬT")  
        else:
            if blood_sugar >= 150:
             print("TỪ CHỐI PHẪU THUẬT")  
            else:
                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
 

