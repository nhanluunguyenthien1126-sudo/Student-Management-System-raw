import random
import time
import os

def generate_vietnamese_name():
    """Hàm tự tạo tên tiếng Việt ngẫu nhiên (không dấu để tránh lỗi font C++)"""
    last_names = ["Nguyen", "Tran", "Le", "Pham", "Hoang", "Phan", "Vu", "Dang", "Bui", "Do", "Ho", "Ngo", "Duong"]
    middle_names = ["Van", "Thi", "Minh", "Gia", "Thanh", "Quang", "Thu", "Ngoc", "Huu", "Duc", "Tuan", "Thuy", "Hoang"]
    first_names = ["An", "Binh", "Chi", "Duy", "Ha", "Linh", "Nam", "Trang", "Anh", "Khang", "Khoa", "Dat", "Tien", "Long"]
    
    return f"{random.choice(last_names)} {random.choice(middle_names)} {random.choice(first_names)}"

def generate_test_data(filename="data/data.txt", num_records=10000):
    start_time = time.time()
    
    # Danh sách dữ liệu mẫu
    majors = ["Toan Tin", "Khoa hoc may tinh", "Det may", "He thong thong tin quan ly", "An toan thong tin"]
    statuses = ["Dang hoc", "Da tot nghiep", "Bao luu", "Dinh chi"]
    
    print("=" * 60)
    print(" BỘ CÔNG CỤ SINH DỮ LIỆU KIỂM THỬ SINH VIÊN (C++ FORMAT)")
    print("=" * 60)
    print(f" [*] File đầu ra   : {os.path.abspath(filename)}")
    print(f" [*] Số lượng      : {num_records:,} bản ghi")
    print(f" [*] Trạng thái    : Đang tiến hành sinh dữ liệu...\n")
    
    # Mở file để ghi. Dùng newline='' để tránh lỗi khoảng trắng dòng trên Windows
    with open(filename, mode='w', encoding='utf-8') as file:
        for i in range(num_records):
            # 1. Mã Sinh Viên (ID): Ví dụ 20230001 (Đảm bảo ID là duy nhất)
            year_enrolled = random.randint(2020, 2024)
            mssv = f"{year_enrolled}{str(i).zfill(4)}"
            
            # 2. Họ và tên
            name = generate_vietnamese_name()
            
            # 3. Ngành học
            major = random.choice(majors)
            
            # 4. Lớp (Ví dụ: IT1-01)
            major_prefix = "".join([word[0] for word in major.split()]).upper()
            class_name = f"{major_prefix}{year_enrolled % 100}-{random.randint(1, 5):02d}"
            
            # 5. Khóa / Năm học
            year_str = f"K{year_enrolled - 1955}" # Ví dụ K65, K66 (HUST format)
            
            # 6. Email (Dựa trên tên và MSSV để tránh trùng lặp)
            name_parts = name.lower().split()
            email_prefix = f"{name_parts[-1]}.{name_parts[0][0]}{name_parts[1][0]}{mssv[-4:]}"
            email = f"{email_prefix}@sis.hust.edu.vn"
            
            # 7. Trạng thái (Nghiêng về 'Dang hoc' nhiều hơn)
            status = random.choices(statuses, weights=[70, 15, 10, 5])[0]
            
            # 8. GPA (Float, làm tròn 2 chữ số thập phân)
            gpa = round(random.uniform(1.0, 4.0), 2)
            
            # Lắp ráp chuỗi dữ liệu (Phân tách bằng dấu phẩy)
            # THỨ TỰ BẮT BUỘC: id, name, className, major, year, email, status, gpa
            row = f"{mssv},{name},{class_name},{major},{year_str},{email},{status},{gpa}\n"
            
            # Ghi vào file
            file.write(row)

    elapsed = time.time() - start_time
    file_size_kb = os.path.getsize(filename) / 1024

    print("=" * 60)
    print(" HOÀN TẤT!")
    print(f" [+] Thời gian chạy: {elapsed:.4f} giây")
    print(f" [+] Dung lượng    : {file_size_kb:.2f} KB")
    print("=" * 60)

if __name__ == "__main__":
    # Bạn có thể thay đổi số lượng ở đây (Ví dụ: 10, 1000, 1000000)
    generate_test_data("data/data.txt", 10000)