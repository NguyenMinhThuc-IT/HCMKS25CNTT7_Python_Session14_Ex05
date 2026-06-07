student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]

def find_student(records, student_id):
    for i in range(len(records)):
        if records[i]["student_id"] == student_id:
            return i
    return -1

def display_statements(records):
    print("\n--- SAO KÊ ĐIỂM SỐ ---")
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu học viên.")
        return
        
    for i in range(len(records)):
        std = records[i]
        points = std["current_points"]
        
        if points < 500:
            status = "Cần tích lũy thêm"
        elif 500 <= points <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"
            
        print(f"{i + 1}. Mã: {std['student_id']} | Tên: {std['name']:<17} | "
              f"Hiện có: {int(std['current_points']):<5} | Đã tiêu: {std['spent_points']:<5} | "
              f"Hoàn trả: {std['refunded_points']:<4} | Hệ số: x{std['multiplier']:.1f} | "
              f"Trạng thái: {status}")
    print("----------------------")

def redeem_rewards(records):
    print("\n--- ĐỔI ĐIỂM LẤY PHẦN THƯỞNG ---")
    raw_id = input("Nhập mã học viên đổi quà: ")
    clean_id = raw_id.strip().upper()
    
    idx = find_student(records, clean_id)
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return
        
    raw_points = input("Nhập số điểm cần tiêu: ").strip()
    try:
        points_to_spend = int(raw_points)
        if points_to_spend <= 0:
            print("Lỗi: Yêu cầu nhập số nguyên dương.")
            return
    except ValueError:
        print("Lỗi: Yêu cầu nhập số nguyên dương.")
        return
        
    if points_to_spend > records[idx]["current_points"]:
        print("Số dư điểm không đủ để thực hiện giao dịch!")
        return
        
    records[idx]["current_points"] -= points_to_spend
    records[idx]["spent_points"] += points_to_spend
    print(f">> Giao dịch thành công! '{records[idx]['name']}' đã tiêu {points_to_spend} điểm. "
          f"Số dư còn lại: {int(records[idx]['current_points'])} điểm.")

def appeal_score(records):
    print("\n--- PHÚC KHẢO BÀI THI ---")
    raw_id = input("Nhập mã học viên cần phúc khảo: ")
    clean_id = raw_id.strip().upper()
    
    idx = find_student(records, clean_id)
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return
        
    raw_points = input("Nhập số điểm hoàn lại: ").strip()
    try:
        points_to_refund = int(raw_points)
        if points_to_refund <= 0:
            print("Lỗi: Yêu cầu nhập số nguyên dương.")
            return
    except ValueError:
        print("Lỗi: Yêu cầu nhập số nguyên dương.")
        return
        
    if points_to_refund > records[idx]["spent_points"]:
        print("Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
        return
        
    records[idx]["spent_points"] -= points_to_refund
    records[idx]["current_points"] += points_to_refund
    records[idx]["refunded_points"] += points_to_refund
    print(f">> Hoàn điểm thành công! '{records[idx]['name']}' được cộng lại {points_to_refund} điểm.")

def activate_multiplier(records):
    print("\n--- KÍCH HOẠT HỆ SỐ NHÂN ĐIỂM ---")
    raw_id = input("Nhập mã học viên nhận hệ số: ")
    clean_id = raw_id.strip().upper()
    
    idx = find_student(records, clean_id)
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return
        
    raw_multiplier = input("Nhập hệ số nhân mới (1.0 - 3.0): ").strip()
    try:
        new_multiplier = float(raw_multiplier)
        if not (1.0 <= new_multiplier <= 3.0):
            print("Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0")
            return
    except ValueError:
        print("Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0")
        return
        
    records[idx]["multiplier"] = new_multiplier
    print(f">> Đã kích hoạt hệ số x{new_multiplier:.1f} cho học viên '{records[idx]['name']}'.")

def grade_assignment(records):
    print("\n--- CHẤM BÀI (THÊM ĐIỂM) ---")
    raw_id = input("Nhập mã học viên vừa nộp bài: ")
    clean_id = raw_id.strip().upper()
    
    idx = find_student(records, clean_id)
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return
        
    raw_score = input("Nhập số điểm gốc đạt được: ").strip()
    try:
        base_score = float(raw_score)
        if base_score <= 0:
            print("Lỗi: Yêu cầu nhập số nguyên dương.")
            return
    except ValueError:
        print("Lỗi: Yêu cầu nhập số nguyên dương.")
        return
        
    std = records[idx]
    actual_score = base_score * std["multiplier"]
    std["current_points"] += actual_score
    
    print(f">> Hệ số hiện tại của '{std['name']}' là x{std['multiplier']:.1f}. Điểm thực nhận: {int(actual_score)}.")
    print(f">> Đã cộng {int(actual_score)} điểm vào tài khoản!")

def main():
    while True:
        print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
        print("1. Hiển thị sao kê điểm số")
        print("2. Đổi điểm lấy phần thưởng")
        print("3. Phúc khảo bài thi (Hoàn điểm)")
        print("4. Kích hoạt (Hệ số nhân điểm)")
        print("5. Chấm bài (thêm điểm)")
        print("6. Thoát chương trình")
        print("=====================================================")
        
        user_choice = input("Chọn chức năng (1-6): ").strip()
        
        if user_choice == "1":
            display_statements(student_records)
        elif user_choice == "2":
            redeem_rewards(student_records)
        elif user_choice == "3":
            appeal_score(student_records)
        elif user_choice == "4":
            activate_multiplier(student_records)
        elif user_choice == "5":
            grade_assignment(student_records)
        elif user_choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống! Chào tạm biệt.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

if __name__ == "__main__":
    main()