yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]


def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    
    return new_prescription
    

today_prescription = update_prescription(yesterday_prescription)


print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription) 

# Lỗi: Dòng lệnh new_prescription = old_prescription không hề tạo ra một danh sách mới. 
# Trong Python, danh sách là một đối tượng có thể thay đổi  
# Khi gán như vậy, cả hai biến new_prescription và old_prescription đều cùng trỏ vào một vùng nhớ duy nhất trên RAM.
# Lỗi 2: 
# Dòng lệnh new_prescription[0].replace("Panadol", "Paracetamol") sẽ không có tác dụng gì cả.
# Chuỗi trong Python là đối tượng không thể thay đổi (immutable). Hàm .replace() không sửa trực tiếp chuỗi gốc mà trả về một chuỗi mới. 
# Vì không gán giá trị trả về này ngược lại vào phần tử chuỗi đó, nên "Panadol" vẫn giữ nguyên là "Panadol". 

