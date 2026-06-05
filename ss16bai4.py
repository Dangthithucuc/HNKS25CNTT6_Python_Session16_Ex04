"""
PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ HÀM (ANALYSIS & DESIGN)

1. Hàm phụ trợ: find_patient_index(records, patient_id)
   - Tên hàm: find_patient_index
   - Input (Tham số): 
     * records: List các chuỗi ký tự (String) chứa thông tin hồ sơ bệnh án dạng "Mã BN-Tên BN-Năm sinh-Chẩn đoán".
     * patient_id: Chuỗi (String) mã bệnh nhân cần tìm kiếm.
   - Output (Trả về): Kiểu số nguyên (int). Trả về vị trí chỉ số (index) trong danh sách nếu tìm thấy, ngược lại trả về -1.

2. Chức năng 1: display_records(records)
   - Tên hàm: display_records
   - Input (Tham số): records (List của các chuỗi hồ sơ bệnh án).
   - Output (Trả về): None (Hàm thực hiện in dữ liệu trực tiếp ra màn hình Console).

3. Chức năng 2: add_patient(records)
   - Tên hàm: add_patient
   - Input (Tham số): records (List của các chuỗi hồ sơ bệnh án gốc để cập nhật thêm mới).
   - Output (Trả về): None (Mạng thay đổi trực tiếp qua cơ chế truyền tham chiếu bộ nhớ).

4. Chức năng 3: update_diagnosis(records)
   - Tên hàm: update_diagnosis
   - Input (Tham số): records (List của các chuỗi hồ sơ bệnh án).
   - Output (Trả về): None.

5. Chức năng 4: generate_age_report(records)
   - Tên hàm: generate_age_report
   - Input (Tham số): records (List của các chuỗi hồ sơ bệnh án).
   - Output (Trả về): None.
"""

def find_patient_index(records, patient_id):
    """Tìm vị trí index của bệnh nhân trong danh sách theo Mã BN"""
    clean_id = patient_id.strip().upper()
    for index, record in enumerate(records):
        info = record.split('-')
        if info[0] == clean_id:
            return index
    return -1

def display_records(records):
    if not records:
        print("\nHệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for idx, record in enumerate(records, start=1):
        info = record.split('-')
        ma_bn = info[0]
        ten_bn = info[1]
        nam_sinh = info[2]
        chan_doan = info[3]
        print(f"{idx}. [{ma_bn}] {ten_bn:<18} | Năm sinh: {nam_sinh} | Chẩn đoán: {chan_doan}")
    print("--------------------------------------------------------------------------")

def add_patient(records):
    """Chức năng 2: Thêm hồ sơ bệnh nhân mới với chuẩn hóa dữ liệu"""
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    ma_bn = input("Nhập mã bệnh nhân: ").strip().upper()
    if not ma_bn:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(records, ma_bn) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    ten_bn_input = input("Nhập tên bệnh nhân: ")
    ten_bn_clean = ten_bn_input.replace('-', ' ')
    ten_bn = " ".join(ten_bn_clean.split()).title()
    if not ten_bn:
        print("Tên bệnh nhân không hợp lệ!")
        return

    current_year = 2026
    while True:
        nam_sinh_input = input("Nhập năm sinh: ").strip()
        if nam_sinh_input.isdigit():
            nam_sinh_int = int(nam_sinh_input)
            if 1900 <= nam_sinh_int <= current_year:
                nam_sinh = nam_sinh_input
                break
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    chan_doan_input = input("Nhập chẩn đoán: ")
    chan_doan_clean = chan_doan_input.replace('-', ' ')
    chan_doan = " ".join(chan_doan_clean.split()).capitalize()
    if not chan_doan:
        print("Chẩn đoán không được để trống!")
        return

    new_record = "-".join([ma_bn, ten_bn, nam_sinh, chan_doan])
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print(f"Sau khi chuẩn hóa, dữ liệu được lưu là:\n{new_record}")

def update_diagnosis(records):
    """Chức năng 3: Cập nhật chẩn đoán bệnh theo Mã BN"""
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    ma_bn = input("Nhập mã bệnh nhân cần cập nhật: ").strip()

    index = find_patient_index(records, ma_bn)
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {ma_bn.upper()}!")
        return
    info = records[index].split('-')
    print(f"\nTìm thấy bệnh nhân: {info[1]}")
    print(f"Chẩn đoán hiện tại: {info[3]}")

    new_diag_input = input("Nhập chẩn đoán mới: ")
    new_diag_clean = new_diag_input.replace('-', ' ')
    new_diag = " ".join(new_diag_clean.split()).capitalize()

    if not new_diag:
        print("Chẩn đoán mới không hợp lệ!")
        return
    info[3] = new_diag
    updated_record = "-".join(info)
    records[index] = updated_record
    print("\nCập nhật chẩn đoán thành công!")
    print(f"Dữ liệu mới được lưu:\n{updated_record}")

def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0
    current_year = 2026

    for record in records:
        info = record.split('-')
        nam_sinh = int(info[2])
        tuoi = current_year - nam_sinh
        if tuoi < 16:
            tre_em += 1
        elif 16 <= tuoi <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")

def main():
    patient_records = [
        "BN001-Nguyen Van A-1985-Viem Phoi",
        "BN002-Tran Thi B-1990-Sot Xuat Huyet",
        "BN003-Le Van C-2015-Viem Phe Quan"
    ]
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_records(patient_records)
        elif choice == "2":
            add_patient(patient_records)
        elif choice == "3":
            update_diagnosis(patient_records)
        elif choice == "4":
            generate_age_report(patient_records)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn số từ 1 đến 5.")

main()