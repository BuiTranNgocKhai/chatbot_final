# chatbot_service/ai_model.py
import time
import random

# --- CÁC MẪU CÂU TRẢ LỜI NGẪU NHIÊN (TẠO CẢM GIÁC SÁNG TẠO) ---
TEMPLATES_FAQ = [
    "Dạ, theo thông tin em nắm được thì: {context}",
    "Về vấn đề này, trung tâm quy định như sau ạ: {context}",
    "Câu trả lời cho bạn là: {context}",
    "Em xin cung cấp thông tin bạn cần: {context}. Bạn cần hỗ trợ gì thêm không ạ?",
]

TEMPLATES_PERSONAL = [
    "Em vừa kiểm tra hồ sơ của bạn, kết quả là: **{context}**",
    "Dữ liệu cá nhân của bạn ghi nhận: **{context}**.",
    "Báo cáo từ hệ thống đào tạo: **{context}**. Chúc bạn học tốt!",
]

TEMPLATES_GREETING = [
    "Chào bạn! Rất vui được hỗ trợ bạn hôm nay. Bạn cần tìm hiểu khóa học nào không?",
    "Xin chào! Tôi là trợ lý ảo AI. Tôi có thể giúp gì cho bạn về học tập và tra cứu?",
    "Hello! Chúc bạn một ngày tốt lành. Hãy đặt câu hỏi cho tôi nhé!",
]

TEMPLATES_THANKS = [
    "Không có chi ạ! Rất vui được giúp bạn.",
    "Dạ, cần thêm thông tin gì bạn cứ hỏi nhé!",
    "Cảm ơn bạn đã quan tâm đến trung tâm!",
]

def generate_internal_rag_response(prompt: str, context_data: str, intent_type: str = "FAQ") -> str:
    """
    Hàm sinh câu trả lời thông minh hơn bằng cách ghép Template ngẫu nhiên.
    """
    time.sleep(0.4) # Giả lập AI đang suy nghĩ

    # --- XỬ LÝ SMALL TALK (Xã giao) ---
    if intent_type == "SMALL_TALK":
        if context_data == "hello":
            return random.choice(TEMPLATES_GREETING)
        elif context_data == "thanks":
            return random.choice(TEMPLATES_THANKS)
        elif context_data == "bye":
            return "Tạm biệt bạn! Hẹn gặp lại sớm nhé."

    # --- XỬ LÝ LỖI ---
    if not context_data or "error" in str(context_data):
        return "Xin lỗi, hiện tại em không tìm thấy dữ liệu phù hợp trong hệ thống."

    # --- SINH CÂU TRẢ LỜI SÁNG TẠO (RAG) ---
    if intent_type == "PERSONALIZED":
        template = random.choice(TEMPLATES_PERSONAL)
        return template.format(context=context_data)
    
    else: # FAQ
        template = random.choice(TEMPLATES_FAQ)
        # Kiểm tra nếu context quá dài thì trả lời trực tiếp cho gọn
        if len(context_data) > 200: 
            return f"{context_data}"
        return template.format(context=context_data)