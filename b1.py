# Lỗi:
# - Cấu trúc if-elif-else chạy từ trên xuống, diều kiện nào đúng trước thì nó dừng.
# - Với nhịp tim = 135, nó thỏa mãn ngay điều kiện "heart_rate > 100" ở đầu nên máy in ra mức (YELLOW) . 
# - Lỗi là do sắp xếp thứ tự: điều kiện rộng (> 100) trước nên chặn mất diều kiện (> 120), làm mức ĐỎ (RED) bị bỏ qua.

# Suửa:
# - Đảo điều kiện lớn nhất và nguy hiểm nhất (> 120) lên làm lệnh "if" đầu tiên. Mức (> 100) đưa xuống làm "elif".

print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 60:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
else:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
print("Triage process completed.")
