# chatbot_service/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

# Import các module đã tạo
from .intent_classifier import classify_intent
from .db_connector import get_faq_answer, get_student_data, log_chat, notify_support
from .ai_model import generate_rag_response

app = FastAPI(title="SORI")

# Định nghĩa cấu trúc dữ liệu cho request từ học viên
class ChatRequest(BaseModel):
    query: str
    student_id: Optional[str] = None # Giả lập ID học viên đã xác thực

@app.get("/")
def home():
    return {"message": "Chatbot AI Service đang hoạt động. Dùng endpoint /chat để tương tác."}

@app.post("/chat")
def chat_handler(request: ChatRequest):
    """Xử lý luồng hội thoại chính của Chatbot AI."""
    
    is_logged_in = request.student_id is not None
    intent, query_keyword = classify_intent(request.query, is_logged_in)
    student_id = request.student_id or "Anonymous"

    print(f"\n--- Xử lý Query: {request.query} ---")
    print(f"Học viên: {student_id}, Đăng nhập: {is_logged_in}, Intent: {intent}")

    # ==================== LUỒNG 1: GENERAL FAQ (Kho Kiến thức Tĩnh) ====================
    if intent == "FAQ":
        response_text = get_faq_answer(query_keyword)
        if response_text:
            log_chat(student_id, request.query, "FAQ_SUCCESS")
            return {"response": response_text, "flow": "FAQ_STATIC"}
        
        # Nếu không tìm thấy, chuyển sang luồng phức tạp
        intent = "COMPLEX"


    # ================== LUỒNG 2: PERSONALIZED QUERY (CSDL + RAG) ==================
    if intent == "PERSONALIZED":
        # 2a. Xác nhận danh tính và truy vấn CSDL
        student_data = get_student_data(student_id, query_keyword)
        
        if "error" in student_data:
            # Nếu có lỗi (ví dụ: ID không hợp lệ), chuyển sang hỗ trợ
            print(f"[ERROR] Truy vấn CSDL thất bại: {student_data['error']}")
            intent = "COMPLEX"
        else:
            # 2b. Xây dựng Prompt RAG
            name = student_data['name']
            retrieved_info = student_data['data']
            
            rag_prompt = f"Học viên {name} đã hỏi: '{request.query}'. Kết quả truy vấn từ CSDL là: '{retrieved_info}'. Dựa vào thông tin này, hãy tạo ra một câu trả lời hoàn chỉnh và thân thiện."
            
            # 2c. Gọi mô hình AI để sinh câu trả lời
            response_text = generate_rag_response(rag_prompt)
            
            log_chat(student_id, request.query, "PERSONALIZED_RAG")
            return {"response": response_text, "flow": "RAG_DYNAMIC"}


    # ==================== LUỒNG 3: COMPLEX QUERY (Chuyển tiếp hỗ trợ) ====================
    if intent == "COMPLEX":
        # 3a. Ghi Log và Thông báo
        log_id = log_chat(student_id, request.query, "NEED_SUPPORT")
        notify_support(log_id)
        
        response_text = "Xin lỗi, câu hỏi này hơi phức tạp và nằm ngoài khả năng xử lý hiện tại của tôi. Tôi đã tạo một ticket hỗ trợ và thông báo tới nhân viên tư vấn. Họ sẽ phản hồi bạn sớm nhất có thể."
        
        return {"response": response_text, "flow": "SUPPORT_FORWARD"}