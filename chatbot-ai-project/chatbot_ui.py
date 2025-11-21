import streamlit as st
import time

# Import logic
from chatbot_service.intent_classifier import classify_intent
from chatbot_service.db_connector import get_student_data, log_chat, notify_support
from db_data import FAQ_DATA 

# --- CẤU HÌNH GIAO DIỆN ---
st.set_page_config(page_title="Chatbot AI SORI", page_icon="", layout="wide")

st.title("Chatbot AI SORI")
st.caption("Hệ thống hỗ trợ học viên của trung tâm abc")
st.divider()

# --- KHỞI TẠO BỘ NHỚ ---
if "current_context" not in st.session_state:
    st.session_state.current_context = None
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Chào bạn! Tôi có thể giúp gì cho bạn hôm nay?"}]

# --- SIDEBAR: CẤU HÌNH & GỢI Ý (PHẦN BẠN CẦN) ---
with st.sidebar:
    st.header("⚙️ Cấu hình Người dùng")
    user_option = st.selectbox(
        "Chọn vai trò:",
        ["Khách (Guest)", "SV001 (Nguyễn Văn A)", "SV002 (Trần Thị B)"]
    )
    
    # XỬ LÝ HIỂN THỊ THEO TRẠNG THÁI ĐĂNG NHẬP
    if "Khách" in user_option:
        IS_LOGGED_IN = False
        STUDENT_ID = "Guest"
        st.warning("🔴 Trạng thái: Chưa đăng nhập")
        
        st.markdown("### Gợi ý chat:")
        st.info(
            """
            **1. Hỏi về khóa học (Kích hoạt bộ nhớ):**
            - *Khóa Python thế nào?*
            - *Khóa Web Fullstack dạy gì?*
            - *Khóa Tester cho người mới*
            
            **2. Hỏi chi tiết (Sau khi hỏi khóa học):**
            - *Học phí bao nhiêu?*
            - *Học trong bao lâu?*
            
            **3. Hỏi tiện ích:**
            - *Pass wifi là gì?*
            - *Gửi xe ở đâu?*
            """
        )
    else:
        IS_LOGGED_IN = True
        STUDENT_ID = user_option.split(" ")[0]
        st.success(f"🟢 Đã đăng nhập: {STUDENT_ID}")
        
        st.markdown("### Gợi ý:")
        st.info(
            """
            **1. Tra cứu học tập:**
            - *Điểm của tôi*
            - *Tôi có bài tập gì không?*
            - *Lịch học tuần này*
            
            **2. Tra cứu tài chính:**
            - *Tôi còn nợ tiền không?*
            - *Trạng thái học phí*
            
            **3. Thông báo:**
            - *Có thông báo gì mới không?*
            """
        )

    # Hiển thị trạng thái bộ nhớ (Để bạn biết bot đang nhớ cái gì)
    st.divider()
    if st.session_state.current_context:
        st.write(f"🧠 **Bot đang nhớ chủ đề:** `{st.session_state.current_context}`")
    else:
        st.write("**Lịch sử chat**")

# --- LOGIC XỬ LÝ THÔNG MINH (CONTEXT AWARE) ---
def get_contextual_answer(intent_key, current_context):
    # Tìm data của khóa học đang được nhớ
    context_item = None
    if current_context:
        for item in FAQ_DATA:
            if item["intent"] == current_context:
                context_item = item
                break
    
    # Trả lời chi tiết dựa trên context
    if context_item and "details" in context_item:
        details = context_item["details"]
        if intent_key == "ask_price": return f"💰 (Về {current_context}) {details['price']}"
        if intent_key == "ask_duration": return f"⏳ (Về {current_context}) {details['duration']}"
        if intent_key == "ask_outcome": return f"🎯 (Về {current_context}) {details['outcome']}"
        
    return None

def process_query(query):
    intent_group, intent_key, default_answer = classify_intent(query, IS_LOGGED_IN)
    response = ""

    # 1. XỬ LÝ NGỮ CẢNH KHÓA HỌC (Context Update)
    # Nếu user nhắc tên khóa học -> Bot ghi nhớ ngay
    if intent_key and "khoa_" in intent_key:
        st.session_state.current_context = intent_key
        response = default_answer # Trả lời giới thiệu khóa học

    # 2. XỬ LÝ CÂU HỎI CHI TIẾT (Context Usage)
    # Nếu user hỏi giá/thời gian -> Bot check xem đang nhớ khóa nào
    elif intent_key in ["ask_price", "ask_duration", "ask_outcome"]:
        context_answer = get_contextual_answer(intent_key, st.session_state.current_context)
        if context_answer:
            response = context_answer
        else:
            response = default_answer # Nếu chưa nhớ gì thì trả lời chung chung

    # 3. CÁC TRƯỜNG HỢP KHÁC
    else:
        # Nếu chào hỏi -> Reset bộ nhớ
        if intent_group == "SMALL_TALK" and intent_key in ["hello", "bye"]:
            st.session_state.current_context = None
            
        if intent_group == "PERSONALIZED":
            data = get_student_data(STUDENT_ID, intent_key)
            response = data.get("data", data.get("error"))
            
        elif intent_group == "COMPLEX":
            if intent_key == "auth_required":
                response = "🔒 **Yêu cầu quyền truy cập:** Vui lòng đăng nhập (Chọn User bên trái) để xem thông tin cá nhân."
            else:
                response = "Xin lỗi, tôi chưa hiểu rõ ý bạn. Bạn có thể hỏi lại cụ thể hơn không?"
                notify_support(log_chat(STUDENT_ID, query, "UNKNOWN"))
        else:
            response = default_answer

    return response

# --- HIỂN THỊ CHAT ---
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Nhập câu hỏi của bạn..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Bot đang trả lời..."):
        res = process_query(prompt)

    st.session_state.messages.append({"role": "assistant", "content": res})
    with st.chat_message("assistant"):
        st.markdown(res)