name = input("Nhập tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))
spo2 = float(input("Nồng độ oxy trong máu (SpO2) (%): "))
heart_rate = int(input("Nhập nhịp tim (lần/phút): "))
bhyt = input("Bệnh nhân có thẻ bảo hiểm y tế (BHYT) không? (yes/no): ").strip().lower()
cash_pay = 500000

if spo2 < 90 or heart_rate > 120:
    red_warning = "Cấp Cứu Khẩn"
elif 90 <= spo2 < 95 or 100 <= heart_rate <= 120:
    yellow_warning = "Theo dõi sát"
else:
    green_warning = "Khám thường"

if age < 6 or age > 80:
    cash_pay = 0
    print("Bệnh nhân được miễn phí khám bệnh do độ tuổi ưu tiên.")
elif bhyt == "yes":
        print("Bệnh nhân có bảo hiểm y tế giảm 50% chi phí khám bệnh. Số tiền phải thanh toán: ", cash_pay * 0.5, "VND")
elif bhyt == "no":
        print("Bệnh nhân không có bảo hiểm y tế, phải thanh toán đầy đủ chi phí khám bệnh: ", cash_pay, "VND")
else:
        print("Vui lòng chỉ nhập 'yes' hoặc 'no'.")
print("-----------------------------------------")
print("Phiếu Khám Bệnh Điện Tử")
print("Tên bệnh nhân: ", name)
print("Tuổi: ", age)
print("Nồng độ oxy trong máu (SpO2): ", spo2, "%")
print("Nhịp tim: ", heart_rate, "lần/phút") 
if 'red_warning' in locals():
    print(red_warning)
if 'yellow_warning' in locals():
    print(yellow_warning)
if 'green_warning' in locals():
    print( green_warning)


