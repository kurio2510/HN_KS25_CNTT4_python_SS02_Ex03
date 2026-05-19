# (1) Phân tích và thiết kế giải pháp
# a) Input / Output
# Input
# Họ và tên bệnh nhân = kiểu chuỗi (string)
# Tuổi bệnh nhân = kiểu số nguyên (int)

# Output
# Nếu dữ liệu sai:
# LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!
# Nếu dữ liệu đúng:
# ----- PHIẾU KHÁM BỆNH -----
# Tên: ...
# Tuổi: ...
# Kết quả phân luồng: ...

# b) Giải pháp
# Kiểm tra lỗi trước
# Dùng if để kiểm tra:
# Tên rỗng hoặc chỉ chứa khoảng trắng
# Tuổi < 0 hoặc > 150

# Nếu sai:
# In lỗi
# Kết thúc chương trình
# Phân luồng bệnh nhân

# Dùng if-elif-else:
# < 6 = Bệnh nhi
# >= 80 = Người cao tuổi
# Còn lại = Khám thường

# c) Pseudocode
# Nhập tên
# Nhập tuổi

# Nếu tên rỗng hoặc tuổi ngoài 0-150:
#     In lỗi
# Ngược lại:
#     Nếu tuổi < 6:
#         phân luồng bệnh nhi
#     elif tuổi >= 80:
#         phân luồng người cao tuổi
#     else:
#         khám thường

#     In phiếu khám

# (2) Triển khai code
patient_name = input("Nhập họ tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))

if patient_name.strip() == "" or patient_age < 0 or patient_age > 150:
    print("LỖI: Thông tin không hợp lệ")

else:
    if patient_age < 6:
        result = "Bệnh nhi"
    elif patient_age >= 80:
        result = "Người cao tuổi"
    else:
        result = "khám thường"

    # In phiếu khám
    print("\n----- PHIẾU KHÁM BỆNH -----")
    print("Tên:", patient_name)
    print("Tuổi:", patient_age)
    print("Kết quả phân luồng:", result)

# Test Cases
# Test 1
# Input:
# Tên: An
# Tuổi: 4

# Output:
# Bệnh nhi

# Test 2
# Input:
# Tên: Ba
# Tuổi: 85

# Output:
# Người cao tuổi

# Test 3
# Input:
# Tên: Minh
# Tuổi: 30

# Output:
# khám thường

# Test 4 (Tên rỗng)
# Input:
# Tên: "   "
# Tuổi: 20

# Output:
# LỖI: Thông tin không hợp lệ

# Test 5 (Tuổi âm)
# Input:
# Tên: Lan
# Tuổi: -5

# Output:
# LỖI: Thông tin không hợp lệ