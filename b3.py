import math
import os
from datetime import datetime, timedelta

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

def show_flights(flight_list):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for idx, flight in enumerate(flight_list, start=1):
        water_boxes = math.ceil(flight["passengers"] / 10)
        print(f"{idx}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | "
              f"Số khách: {flight['passengers']} | Dự phòng: {water_boxes} thùng nước.")

def check_duplicate_id(flight_id, flight_list):
    flight_id = flight_id.strip().upper()
    for f in flight_list:
        if f["flight_id"] == flight_id:
            return True
    return False

def add_flight(flight_list):
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    flight_id = input("Nhập mã chuyến bay: ").strip().upper()
    if check_duplicate_id(flight_id, flight_list):
        print(">> Lỗi: Mã chuyến bay đã tồn tại!")
        return
    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        duration_min = int(input("Nhập số phút bay: "))
        datetime.strptime(depart_time, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        print(">> Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        return
    flight_list.append({
        "flight_id": flight_id,
        "passengers": passengers,
        "depart_time": depart_time,
        "duration_min": duration_min
    })
    print(f">> Thêm chuyến bay {flight_id} thành công!")

def calculate_eta(flight_list):
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    for f in flight_list:
        if f["flight_id"] == flight_id:
            depart_time = datetime.strptime(f["depart_time"], "%Y-%m-%d %H:%M:%S")
            eta = depart_time + timedelta(minutes=f["duration_min"])
            print(f"-> Chuyến bay {flight_id} cất cánh lúc: {f['depart_time']}")
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
            return
    print(">> Không tìm thấy chuyến bay!")

def create_log_folder():
    print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    folder_name = "aviation_logs"
    if os.path.exists(folder_name):
        print("[SYSTEM] Thư mục đã tồn tại, bỏ qua bước khởi tạo")
    else:
        os.mkdir(folder_name)
        print("[SYSTEM] Thư mục 'aviation_logs' chưa tồn tại. Đang tiến hành khởi tạo...")
        print("[SYSTEM] Tạo thư mục thành công!")

while True:
    print("===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
    print("1. Hiển thị lịch trình và Thống kê hậu cần")
    print("2. Tiếp nhận chuyến bay mới")
    print("3. Tính thời gian hạ cánh dự kiến (ETA)")
    print("4. Khởi tạo thư mục lưu trữ log hệ thống")
    print("5. Thoát chương trình")
    print("==================================================")
    try:
        choice = int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print(">> Lỗi: Vui lòng nhập số từ 1-5!")
        continue
    if choice == 1:
        show_flights(flights)
    elif choice == 2:
        add_flight(flights)
    elif choice == 3:
        calculate_eta(flights)
    elif choice == 4:
        create_log_folder()
    elif choice == 5:
        print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
        break
    else:
        print(">> Lỗi: Vui lòng nhập số từ 1-5!")