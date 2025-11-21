# chatbot_service/db_connector.py
import time
from db_data import STUDENT_DATA

def get_student_data(student_id: str, data_type: str) -> dict:
    time.sleep(0.2) # Giả lập loading
    
    student = STUDENT_DATA.get(student_id)
    if not student:
        return {"error": "Không tìm thấy dữ liệu học viên."}
    
    name = student["name"]
    
    # --- XỬ LÝ CÁC LOẠI DỮ LIỆU ---
    if data_type == "grade":
        val = student['grade'] if student['grade'] is not None else "Chưa cập nhật"
        return {"name": name, "data": f"Điểm trung bình: **{val}**"}
    
    elif data_type == "schedule":
        return {"name": name, "data": f"Lịch học: {student['schedule']}"}
    
    elif data_type == "tuition":
        status = student['tuition']
        # Thêm icon cảnh báo nếu nợ
        icon = "✅" if "Đã" in status else "⚠️"
        return {"name": name, "data": f"{icon} Tình trạng: {status}"}
    
    elif data_type == "assignments":
        # Trả về danh sách bài tập định dạng xuống dòng
        tasks = student['assignments']
        if not tasks: return {"name": name, "data": "Bạn không có bài tập nào cần làm. Quẩy thôi! 🎉"}
        
        formatted_tasks = "\n".join([f"- 📝 {t}" for t in tasks])
        return {"name": name, "data": f"Danh sách bài tập:\n{formatted_tasks}"}
    
    elif data_type == "notifications":
        notifs = student['notifications']
        if not notifs: return {"name": name, "data": "Không có thông báo mới."}
        
        formatted_notifs = "\n".join([f"- 🔔 {n}" for n in notifs])
        return {"name": name, "data": f"Thông báo riêng cho bạn:\n{formatted_notifs}"}
    
    return {"error": "Yêu cầu không hợp lệ."}

# Logic Log (Giữ nguyên)
def log_chat(student_id: str, query: str, log_type: str):
    print(f"[LOG] User: {student_id} | Query: {query} | Type: {log_type}")
    return int(time.time())

def notify_support(log_id):
    print(f"[SUPPORT] Ticket created: {log_id}")