# chatbot_service/intent_classifier.py
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import random
from db_data import FAQ_DATA

print("⏳ Đang tải bộ não AI (all-MiniLM-L6-v2)...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# --- CHUẨN BỊ DỮ LIỆU FAQ ---
corpus_sentences = []
corpus_metadata = []

for item in FAQ_DATA:
    keywords = item["intent"].split("_") 
    for question in item["questions"]:
        corpus_sentences.append(question)
        corpus_metadata.append({
            "intent": item["intent"],
            "answers": item["answers"],
            "keywords": keywords
        })

print("🧠 AI đang học dữ liệu...")
corpus_embeddings = model.encode(corpus_sentences)
print("✅ AI đã sẵn sàng!")

# --- ĐỊNH NGHĨA TỪ KHÓA CÁ NHÂN (Dùng chung cho cả Login và Guest) ---
PERSONAL_KEYWORDS_MAP = {
    "grade": ["điểm", "kết quả", "bảng điểm", "hạnh kiểm"],
    "schedule": ["lịch học", "thời khóa biểu", "khi nào đi học", "phòng học"],
    "tuition": ["nợ", "học phí của tôi", "đóng tiền", "công nợ"],
    "assignments": ["bài tập", "deadline", "nộp bài"],
    "notifications": ["thông báo", "tin nhắn"]
}

def classify_intent(user_query: str, is_logged_in: bool) -> tuple[str, str, str]:
    """
    Phân loại ý định với cơ chế CHẶN (Guard Clause) cho khách.
    """
    query_lower = user_query.lower()

    # ==================================================================
    # BƯỚC 1: KIỂM TRA Ý ĐỊNH CÁ NHÂN (QUÉT TỪ KHÓA TRƯỚC TIÊN)
    # ==================================================================
    detected_personal_key = None
    
    # Quét xem câu hỏi có chứa từ khóa cá nhân nào không
    for key, keywords in PERSONAL_KEYWORDS_MAP.items():
        if any(kw in query_lower for kw in keywords):
            detected_personal_key = key
            break
    
    # NẾU PHÁT HIỆN LÀ CÂU HỎI CÁ NHÂN
    if detected_personal_key:
        if is_logged_in:
            # Đã đăng nhập -> Vào Luồng 2
            return "PERSONALIZED", detected_personal_key, ""
        else:
            # Chưa đăng nhập -> CHẶN NGAY -> Đẩy sang Luồng 3 (Complex)
            # Không cho phép AI FAQ chạy nữa để tránh trả lời bừa
            return "COMPLEX", "auth_required", ""

    # ==================================================================
    # BƯỚC 2: TÌM KIẾM THÔNG MINH (FAQ / SMALL TALK)
    # (Chỉ chạy xuống đây nếu KHÔNG PHẢI câu hỏi cá nhân)
    # ==================================================================
    
    query_embedding = model.encode([user_query])
    semantic_scores = cosine_similarity(query_embedding, corpus_embeddings)[0]
    
    final_scores = semantic_scores.copy()
    
    # Keyword Boosting
    for idx, meta in enumerate(corpus_metadata):
        boost_score = 0
        for kw in meta["keywords"]:
            if kw in query_lower:
                boost_score += 0.15
        final_scores[idx] += boost_score

    best_match_index = np.argmax(final_scores)
    best_score = final_scores[best_match_index]
    best_match_data = corpus_metadata[best_match_index]
    
    print(f"DEBUG: Query='{user_query}' | Match='{corpus_sentences[best_match_index]}' | Score={best_score:.2f}")

    if best_score > 0.40: # Ngưỡng tự tin
        intent = best_match_data["intent"]
        answer = random.choice(best_match_data["answers"])

        if intent in ["hello", "ask_name", "thank_you", "bot_feeling", "compliment"]:
            return "SMALL_TALK", intent, answer
        else:
            return "FAQ", intent, answer
            
    # Nếu không hiểu -> Luồng 3
    return "COMPLEX", "unknown", ""