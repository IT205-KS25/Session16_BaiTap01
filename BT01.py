patient_diagnoses = ["Sốt Xuất Huyết"]

# Câu 1: Tại sao strip() và title() không thay đổi raw_diagnosis?
# --> String trong Python có tính BẤT BIẾN (Immutable) - tức là sau khi tạo ra, chuỗi gốc KHÔNG THỂ bị sửa đổi trực tiếp. Các hàm strip(), title()... không sửa chuỗi gốc mà tạo ra một chuỗi MỚI rồi trả về (return). Nếu không gán lại vào biến, chuỗi mới đó bị bỏ đi ngay → raw_diagnosis vẫn không đổi.
# Câu 2: 
# --> Cần gán lại biến để lưu kết quả. Phải gán kết quả trả về vào chính biến đó (hoặc biến mới) thì mới có tác dụng.
# Câu 3: extend() hoạt động thế nào khi truyền vào một String? 
# --> extend() duyệt qua từng PHẦN TỬ của iterable rồi thêm lần lượt vào list. Vì String là iterable của từng KÝ TỰ, nên extend() tách chuỗi thành từng chữ cái riêng lẻ rồi nhồi vào list → xuất hiện 'v', 'i', 'E', 'm'... rời rạc.
# Câu 4: Dùng append() thay cho extend()
# --> append() thêm NGUYÊN VẸN 1 phần tử vào cuối list, không tách nhỏ. Dù truyền vào chuỗi, số, hay list... nó đều thêm cả khối đó như 1 phần tử duy nhất.

def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()   
    current_list.append(raw_diagnosis) 
    return current_list

new_diagnosis = "  viEm phE QUan  "
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)
