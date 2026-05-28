import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import os

# ==========================================
# CẤU HÌNH HỆ THỐNG
# ==========================================
# Đường dẫn file thực thi C++ nằm cùng thư mục với script GUI
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
FILE_CPP = os.path.join(SCRIPT_DIR, "main.exe" if os.name == 'nt' else "main")
SUBPROCESS_CWD = ROOT_DIR

# ==========================================
# HÀM TƯƠNG TÁC BACKEND C++
# ==========================================
def goi_backend(input_data):
    """Hàm trung tâm giao tiếp với C++ qua đường ống (pipeline)"""
    if not os.path.exists(FILE_CPP):
        messagebox.showerror("Lỗi", f"Không tìm thấy file C++ backend: {FILE_CPP}\nVui lòng biên dịch code C++ trước!")
        return None

    try:
        # Ẩn cửa sổ console đen chớp lên trên Windows
        startupinfo = None
        if os.name == 'nt':
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        ket_qua = subprocess.run(
            [FILE_CPP], 
            input=input_data, 
            text=True, 
            capture_output=True, 
            encoding='utf-8',
            startupinfo=startupinfo,
            cwd=SUBPROCESS_CWD
        )
        return ket_qua.stdout.strip()
    except Exception as e:
        messagebox.showerror("Lỗi Kết Nối", str(e))
        return None

def sanitize(text):
    return str(text).strip().replace('\n', ' ').replace(',', ' ')

# ==========================================
# CÁC CHỨC NĂNG NGHIỆP VỤ
# ==========================================
def lam_moi_form():
    for key in entries:
        entries[key].delete(0, tk.END)
    combo_trangthai.current(0)

def tai_danh_sach():
    bang_sv.delete(*bang_sv.get_children())
    # Gọi C++ luồng 3: ExportToPython
    phan_hoi = goi_backend("3\n")
    if phan_hoi:
        for dong in phan_hoi.split('\n'):
            if dong.strip() and "ERROR" not in dong:
                thong_tin = dong.split(',')
                if len(thong_tin) == 8:
                    bang_sv.insert("", "end", values=thong_tin)

def them_sv():
    ma, ten, lop, nganh, nam, email, diem = [sanitize(entries[k].get()) for k in ["ma", "ten", "lop", "nganh", "nam", "email", "diem"]]
    trangthai = combo_trangthai.get()
    
    if not ma or not ten or not diem:
        messagebox.showwarning("Cảnh báo", "Mã SV, Họ Tên và Điểm không được để trống!")
        return

    # Đúng chuẩn thứ tự C++: choice -> id -> name -> className -> major -> year -> email -> status -> gpa
    du_lieu_gui = f"1\n{ma}\n{ten}\n{lop}\n{nganh}\n{nam}\n{email}\n{trangthai}\n{diem}\n"
    ket_qua = goi_backend(du_lieu_gui)
    
    if ket_qua and "SUCCESS_ADD" in ket_qua:
        messagebox.showinfo("Thành công", "Đã thêm sinh viên mới!")
        lam_moi_form()
        tai_danh_sach()
    else:
        messagebox.showerror("Lỗi", "Không thể thêm! Có thể ID này đã tồn tại trong Hashmap.")

def sua_sv():
    ma = sanitize(entries["ma"].get())
    if not ma:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập Mã SV hoặc chọn trên bảng để sửa!")
        return

    ten, lop, nganh, nam, email, diem = [sanitize(entries[k].get()) for k in ["ten", "lop", "nganh", "nam", "email", "diem"]]
    trangthai = combo_trangthai.get()

    du_lieu_gui = f"5\n{ma}\n{ten}\n{lop}\n{nganh}\n{nam}\n{email}\n{trangthai}\n{diem}\n"
    ket_qua = goi_backend(du_lieu_gui)
    
    if ket_qua and "SUCCESS_UPDATE" in ket_qua:
        messagebox.showinfo("Thành công", "Cập nhật dữ liệu thành công!")
        tai_danh_sach()
    else:
        messagebox.showerror("Lỗi", f"Không tìm thấy sinh viên mã {ma}!")

def xoa_sv():
    ma = sanitize(entries["ma"].get())
    if not ma:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập Mã SV cần xóa!")
        return

    if messagebox.askyesno("Xác nhận", f"Bạn có chắc muốn xóa sinh viên {ma}?"):
        ket_qua = goi_backend(f"2\n{ma}\n")
        if ket_qua and "SUCCESS_DELETE" in ket_qua:
            messagebox.showinfo("Thành công", "Đã xóa sinh viên khỏi cấu trúc dữ liệu!")
            lam_moi_form()
            tai_danh_sach()
        else:
            messagebox.showerror("Lỗi", "Không tìm thấy mã sinh viên này để xóa!")

def sap_xep_gpa():
    ket_qua = goi_backend("4\n")
    if ket_qua and "SUCCESS_SORT" in ket_qua:
        messagebox.showinfo("Thành công", "Đã sắp xếp danh sách theo thuật toán Merge Sort!")
        tai_danh_sach()

def tim_kiem():
    lenh_nhap = sanitize(entry_timkiem.get().strip().lower())
    bang_sv.delete(*bang_sv.get_children())
    
    if not lenh_nhap:
        tai_danh_sach()
        return

    # Nếu cú pháp là 'gpa 3.5' thì gọi chức năng 7
    if lenh_nhap.startswith("gpa"):
        try:
            diem = float(lenh_nhap.split()[1])
            phan_hoi = goi_backend(f"7\n{diem}\n")
        except:
            messagebox.showwarning("Lỗi", "Cú pháp tìm điểm sai. Ví dụ đúng: gpa 3.5")
            tai_danh_sach()
            return
    # Ngược lại tìm theo ID (chức năng 6)
    else:
        lenh_goc = sanitize(entry_timkiem.get().strip())
        phan_hoi = goi_backend(f"6\n{lenh_goc}\n")

    if not phan_hoi or "ERROR_NOT_FOUND" in phan_hoi:
        messagebox.showinfo("Kết quả", "Không tìm thấy dữ liệu khớp yêu cầu!")
    else:
        for dong in phan_hoi.split('\n'):
            if dong.strip() and "ERROR_NOT_FOUND" not in dong:
                bang_sv.insert("", "end", values=dong.split(','))

def do_du_lieu_len_form(event):
    hang = bang_sv.selection()
    if not hang: return
    gia_tri = bang_sv.item(hang[0])['values']
    
    lam_moi_form()
    
    # 0:id, 1:name, 2:className, 3:major, 4:year, 5:email, 6:status, 7:gpa
    danh_sach_keys = ["ma", "ten", "lop", "nganh", "nam", "email"]
    for idx, key in enumerate(danh_sach_keys):
        entries[key].insert(0, gia_tri[idx])
        
    combo_trangthai.set(gia_tri[6]) 
    entries["diem"].insert(0, gia_tri[7])

# ==========================================
# THIẾT KẾ GIAO DIỆN CHÍNH
# ==========================================
root = tk.Tk()
root.title("Hệ Thống Quản Lý Sinh Viên (C++ Backend)")
root.geometry("1100x600")
root.configure(bg="#f4f4f9")

style = ttk.Style()
if "clam" in style.theme_names():
    style.theme_use("clam")
style.configure("Treeview.Heading", font=('Arial', 10, 'bold'), background="#d0e8f2")

# --- BẢNG TRÁI: NHẬP LIỆU ---
frame_trai = tk.Frame(root, bg="white", padx=15, pady=15, relief="groove", borderwidth=1)
frame_trai.pack(side="left", fill="y", padx=10, pady=10)

tk.Label(frame_trai, text="THÔNG TIN SINH VIÊN", font=("Arial", 14, "bold"), bg="white").grid(row=0, column=0, columnspan=2, pady=(0,15))

truong_du_lieu = [
    ("Mã SV:", "ma"), ("Họ Tên:", "ten"), ("Lớp:", "lop"),
    ("Ngành:", "nganh"), ("Khóa/Năm:", "nam"), ("Email:", "email"), ("Điểm GPA:", "diem")
]

entries = {}
row_idx = 1
for nhan, key in truong_du_lieu:
    tk.Label(frame_trai, text=nhan, bg="white", font=("Arial", 10)).grid(row=row_idx, column=0, sticky="w", pady=5)
    entry = ttk.Entry(frame_trai, width=28)
    entry.grid(row=row_idx, column=1, pady=5)
    entries[key] = entry
    row_idx += 1

# Trạng thái đặt riêng vì là Combobox (nằm trước GPA trong backend)
tk.Label(frame_trai, text="Trạng thái:", bg="white").grid(row=7, column=0, sticky="w", pady=5)
combo_trangthai = ttk.Combobox(frame_trai, values=["Đang học", "Bảo lưu", "Đã tốt nghiệp"], width=25, state="readonly")
combo_trangthai.grid(row=7, column=1, pady=5)
combo_trangthai.current(0)
# Đẩy entry Điểm xuống dưới Trạng thái về mặt hiển thị UI
entries["diem"].grid(row=8, column=1)
tk.Label(frame_trai, text="Điểm GPA:", bg="white").grid(row=8, column=0, sticky="w")

# Nút thao tác
frame_nut = tk.Frame(frame_trai, bg="white")
frame_nut.grid(row=9, column=0, columnspan=2, pady=15)
tk.Button(frame_nut, text="Thêm", bg="#4CAF50", fg="white", width=8, command=them_sv).pack(side="left", padx=2)
tk.Button(frame_nut, text="Sửa", bg="#2196F3", fg="white", width=8, command=sua_sv).pack(side="left", padx=2)
tk.Button(frame_nut, text="Xóa", bg="#f44336", fg="white", width=8, command=xoa_sv).pack(side="left", padx=2)
tk.Button(frame_nut, text="Xóa Form", bg="#9E9E9E", fg="white", width=8, command=lam_moi_form).pack(side="left", padx=2)

tk.Button(frame_trai, text="Sắp Xếp Danh Sách Theo GPA", bg="#FF9800", fg="white", font=("Arial", 10, "bold"), command=sap_xep_gpa).grid(row=10, column=0, columnspan=2, sticky="we", pady=5)

# --- BẢNG PHẢI: HIỂN THỊ DỮ LIỆU ---
frame_phai = tk.Frame(root, bg="white", padx=10, pady=10)
frame_phai.pack(side="right", fill="both", expand=True, padx=10, pady=10)

frame_timkiem = tk.Frame(frame_phai, bg="white")
frame_timkiem.pack(fill="x", pady=(0, 10))
tk.Label(frame_timkiem, text="Tìm kiếm (ID hoặc 'gpa [điểm]'):", bg="white").pack(side="left")
entry_timkiem = ttk.Entry(frame_timkiem, width=30)
entry_timkiem.pack(side="left", padx=5)
tk.Button(frame_timkiem, text="Tìm", bg="#3F51B5", fg="white", command=tim_kiem).pack(side="left")
tk.Button(frame_timkiem, text="Tải lại toàn bộ", command=tai_danh_sach).pack(side="right")

columns = ("id", "name", "class", "major", "year", "email", "status", "gpa")
bang_sv = ttk.Treeview(frame_phai, columns=columns, show="headings", height=20)

headers = {"id": ("Mã SV", 70), "name": ("Họ Tên", 150), "class": ("Lớp", 70), "major": ("Ngành", 120), 
           "year": ("Khóa", 60), "email": ("Email", 140), "status": ("Trạng thái", 80), "gpa": ("GPA", 50)}

for col, (text, width) in headers.items():
    bang_sv.heading(col, text=text)
    bang_sv.column(col, width=width, anchor="center" if col not in ["name", "email"] else "w")

scrollbar = ttk.Scrollbar(frame_phai, orient="vertical", command=bang_sv.yview)
bang_sv.configure(yscrollcommand=scrollbar.set)
bang_sv.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

bang_sv.bind("<ButtonRelease-1>", do_du_lieu_len_form)

# Tải dữ liệu ban đầu
tai_danh_sach()
root.mainloop()