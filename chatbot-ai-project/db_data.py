# db_data.py

# =============================================================================
# PHẦN 1: KHO TRI THỨC FAQ & KỊCH BẢN (SCENARIOS)
# Cấu trúc: 
# - "questions": Danh sách câu hỏi để AI học (Training phrases)
# - "answers": Danh sách câu trả lời để chọn ngẫu nhiên (Variety)
# - "details": (Tùy chọn) Dữ liệu chi tiết để phục vụ tính năng NHỚ NGỮ CẢNH
# =============================================================================

FAQ_DATA = [
    # ---------------------------------------------------------
    # NHÓM 1: CÁC KHÓA HỌC (KÈM THÔNG TIN CHI TIẾT ĐỂ CHAT LIÊN TỤC)
    # ---------------------------------------------------------
    {
        "intent": "khoa_python",
        "questions": [
            "Khóa Python", "Học Python cơ bản", "Lớp Python", "Python cho người mới", 
            "Bắt đầu học lập trình thì học gì", "Python Foundation", "Học code python"
        ],
        "answers": [
            "Khóa Python Foundation (2 tháng) là lựa chọn tốt nhất cho người mới bắt đầu (Newbie). Bạn muốn biết về 'Học phí' hay 'Lộ trình' khóa này?",
            "Python là ngôn ngữ dễ học nhất. Bên mình có lớp Foundation khai giảng hàng tháng. Bạn quan tâm đến 'Giá tiền' hay 'Lịch học'?"
        ],
        # DỮ LIỆU NGỮ CẢNH (Để trả lời khi user hỏi cộc lốc: "Bao nhiêu tiền?")
        "details": {
            "price": "Học phí khóa Python là 3.000.000đ (Đã bao gồm giáo trình).",
            "duration": "Thời lượng: 2 tháng (24 buổi), tuần học 3 buổi.",
            "difficulty": "Khóa này rất dễ, dành cho người chưa biết gì về IT (Zero to Hero).",
            "outcome": "Đầu ra: Tự viết được Tool Automation, xử lý Excel tự động và tư duy lập trình vững chắc."
        }
    },
    {
        "intent": "khoa_web_fullstack",
        "questions": [
            "Khóa Web Fullstack", "Học làm web", "Lập trình web", "ReactJS NodeJS", 
            "Khóa Front-end", "Làm website bán hàng", "Backend Nodejs"
        ],
        "answers": [
            "Khóa Web Fullstack (6 tháng) đào tạo từ A-Z để đi làm ngay. Bạn muốn hỏi về 'Học phí' hay 'Cam kết việc làm'?",
            "Đây là khóa học chủ đạo của trung tâm. Đào tạo ReactJS và NodeJS. Bạn cần thông tin về 'Giá' hay 'Thời gian học'?"
        ],
        "details": {
            "price": "Học phí trọn gói khóa Web là 15.000.000đ (Hỗ trợ trả góp 0%).",
            "duration": "Lộ trình dài 6 tháng, thực chiến dự án thương mại điện tử.",
            "difficulty": "Khóa này khá nặng, cường độ cao (Bootcamp), yêu cầu cam kết thời gian.",
            "outcome": "Đầu ra: Có thể ứng tuyển vị trí Fullstack Developer mức lương 8-15tr."
        }
    },
    {
        "intent": "khoa_tester",
        "questions": [
            "Khóa Tester", "Học kiểm thử", "Tester cho người trái ngành", "QA QC", 
            "Kiểm thử phần mềm", "Automation test"
        ],
        "answers": [
            "Khóa Tester (3 tháng) đào tạo cả Manual và Automation. Rất hợp với nữ hoặc người trái ngành. Bạn quan tâm 'Chi phí' hay 'Cơ hội việc làm'?",
            "Nghề Tester đang rất khát nhân lực. Khóa này dạy kỹ từ SQL đến Selenium. Bạn muốn biết 'Học phí' không?"
        ],
        "details": {
            "price": "Học phí ưu đãi là 4.500.000đ/khóa.",
            "duration": "Học trong 3 tháng. 1.5 tháng Manual và 1.5 tháng Automation.",
            "difficulty": "Khóa này nhẹ nhàng hơn lập trình, không đòi hỏi tư duy logic quá phức tạp.",
            "outcome": "Đầu ra: Ứng tuyển vị trí Fresher Tester/QA."
        }
    },
    {
        "intent": "khoa_data_science",
        "questions": [
            "Khóa Data Science", "Khoa học dữ liệu", "Phân tích dữ liệu", "AI Machine Learning", 
            "Big Data", "Học AI"
        ],
        "answers": [
            "Khóa Data Science (4 tháng) dành cho những bạn thích làm việc với dữ liệu và thuật toán. Bạn muốn hỏi 'Giá' hay 'Yêu cầu đầu vào'?",
        ],
        "details": {
            "price": "Học phí là 12.000.000đ.",
            "duration": "Kéo dài 4 tháng.",
            "difficulty": "Khá khó, yêu cầu tư duy Toán học và Xác suất thống kê tốt.",
            "outcome": "Đầu ra: Data Analyst hoặc Junior Data Scientist."
        }
    },

    # ---------------------------------------------------------
    # NHÓM 2: CÂU HỎI CHUNG & NGỮ CẢNH (CONTEXT-DEPENDENT)
    # (Những câu hỏi này sẽ kích hoạt logic tìm trong 'details' của khóa học đang nói)
    # ---------------------------------------------------------
    {
        "intent": "ask_price",
        "questions": [
            "Bao nhiêu tiền", "Học phí", "Giá sao", "Tốn kém không", "Chi phí", 
            "Học hết bao nhiêu lúa", "Giá rổ thế nào", "Tiền học"
        ],
        "answers": [
            "Học phí dao động từ 3tr - 15tr tùy khóa. Bạn đang hỏi cho khóa nào (Python, Web, Tester)?",
            "Tùy vào lộ trình bạn chọn ạ. Ví dụ Python là 3tr, Web là 15tr. Bạn quan tâm khóa nào?"
        ]
    },
    {
        "intent": "ask_duration",
        "questions": [
            "Học bao lâu", "Mất mấy tháng", "Thời gian học", "Lộ trình dài không", 
            "Mấy buổi", "Khi nào xong"
        ],
        "answers": [
            "Các khóa ngắn hạn khoảng 2-3 tháng, khóa chuyên sâu khoảng 5-6 tháng ạ.",
            "Thời gian học tùy thuộc vào từng môn. Bạn hỏi cho khóa nào để mình check nhé?"
        ]
    },
    {
        "intent": "ask_outcome",
        "questions": [
            "Học xong làm được gì", "Đầu ra thế nào", "Có xin được việc không", 
            "Cam kết đầu ra", "Mục tiêu khóa học"
        ],
        "answers": [
            "Học xong bên mình cam kết bạn sẽ làm được dự án thực tế. Cụ thể bạn hỏi môn nào?",
            "Tất cả các khóa đều hướng tới đi làm doanh nghiệp. Bạn đang nhắm đến vị trí nào (Dev, Tester, DA)?"
        ]
    },

    # ---------------------------------------------------------
    # NHÓM 3: GIAO TIẾP XÃ GIAO (SMALL TALK)
    # ---------------------------------------------------------
    {
        "intent": "hello",
        "questions": [
            "Xin chào", "Hi", "Hello", "Chào bạn", "Hế lô", "Có ai ở đó không", 
            "Chào ad", "Hi bot", "Good morning", "Alo alo", "Bot ơi"
        ],
        "answers": [
            "Chào bạn! Rất vui được gặp bạn. Tôi có thể giúp gì về khóa học hay thông tin cá nhân không?",
            "Hi! Chúc bạn một ngày năng lượng. Bạn cần tra cứu gì nhỉ?",
            "Xin chào! Tôi là trợ lý ảo AI. Hãy hỏi tôi bất cứ điều gì nhé!"
        ]
    },
    {
        "intent": "bye",
        "questions": ["Tạm biệt", "Bye", "Gặp lại sau", "Thôi không hỏi nữa", "Đi ngủ đây", "See you"],
        "answers": [
            "Tạm biệt bạn! Hẹn gặp lại nhé.",
            "Bye bye! Chúc bạn một ngày tốt lành.",
            "Rất vui được hỗ trợ bạn. Khi nào cần cứ nhắn mình nha!"
        ]
    },
    {
        "intent": "thank_you",
        "questions": ["Cảm ơn", "Thanks", "Ok cảm ơn", "Tốt quá", "Hay quá", "Thank you", "Đa tạ"],
        "answers": [
            "Không có chi! Cần gì cứ hỏi mình nhé.",
            "Rất vui được giúp bạn. Chúc bạn học tốt!",
            "Okela! Đừng ngần ngại nhắn tin nếu cần hỗ trợ thêm nha."
        ]
    },
    {
        "intent": "compliment",
        "questions": ["Giỏi quá", "Thông minh thế", "Xịn xò", "Good job", "Tuyệt vời", "Bot khôn thế"],
        "answers": [
            "Hihi, cảm ơn bạn quá khen! Mình vẫn đang học hỏi thêm mỗi ngày ạ.",
            "Nghe bạn khen mình vui lắm! Mình sẽ cố gắng hỗ trợ tốt hơn nữa.",
            "Cảm ơn bạn nha! Có bạn động viên mình thấy code chạy mượt hẳn :D"
        ]
    },

    # ---------------------------------------------------------
    # NHÓM 4: QUY ĐỊNH & TIỆN ÍCH (ADMIN & FACILITIES)
    # ---------------------------------------------------------
    {
        "intent": "khuyen_mai",
        "questions": ["Khuyến mãi", "Giảm giá", "Ưu đãi", "Sale", "Voucher", "Có code giảm giá không"],
        "answers": [
            "🔥 Tin hot: Giảm 10% nếu đóng trọn gói trước khai giảng!",
            "Giảm 500k/người cho nhóm đăng ký 3 người. Rủ bạn bè đi học chung cho vui nhé!",
            "Sinh viên luôn được giảm thêm 5% học phí ạ."
        ]
    },
    {
        "intent": "tra_gop",
        "questions": ["Trả góp", "Đóng nhiều lần", "Chia đợt đóng", "Nợ học phí được không"],
        "answers": [
            "Có hỗ trợ trả góp 0% qua thẻ tín dụng 25 ngân hàng.",
            "Bạn có thể chia học phí làm 2 đợt đóng (60% và 40%) nhé."
        ]
    },
    {
        "intent": "bao_luu",
        "questions": ["Bảo lưu", "Nghỉ học tạm thời", "Dừng học", "Xin nghỉ một thời gian"],
        "answers": [
            "Bạn được bảo lưu tối đa 6 tháng (phí 200k). Nhớ làm đơn trước khi nghỉ 3 ngày.",
            "Chính sách bảo lưu áp dụng cho học viên chưa học quá 50% số buổi."
        ]
    },
    {
        "intent": "wifi",
        "questions": ["Wifi", "Mạng", "Pass wifi", "Internet", "Mật khẩu mạng"],
        "answers": [
            "Wifi Free tốc độ cao. Tên: 'DevPro_Student', Pass: 'DevPro2025'.",
            "Pass wifi là '1den9' nhé bạn ơi. Căng đét luôn!"
        ]
    },
    {
        "intent": "gui_xe",
        "questions": ["Gửi xe", "Bãi xe", "Đậu xe", "Để xe ở đâu", "Gửi xe có mất tiền không"],
        "answers": [
            "Xe máy gửi miễn phí dưới hầm B1 (nhớ mang thẻ học viên).",
            "Ô tô bạn gửi bãi đối diện tòa nhà nhé."
        ]
    },
    {
        "intent": "dia_chi",
        "questions": ["Địa chỉ", "Ở đâu", "Vị trí", "Trung tâm nằm chỗ nào"],
        "answers": [
            "CS1: 123 Nguyễn Văn Cừ, Quận 5. CS2: Tòa nhà TechPark, Quận 9.",
            "Bạn tìm 'Trung tâm ABC' trên Google Maps là ra ngay nhé."
        ]
    }
]

# =============================================================================
# PHẦN 2: DỮ LIỆU HỌC VIÊN CHI TIẾT (CÁ NHÂN HÓA)
# =============================================================================
STUDENT_DATA = {
    "SV001": {
        "name": "Nguyễn Văn A",
        "grade": 8.5,
        "tuition": "Đã hoàn thành (100%)",
        "schedule": "T2-T4-T6 (19:30 - 21:30) tại Phòng Lab 3",
        "assignments": [
            "Bài tập Python 1: Xử lý chuỗi (Deadline: 25/10)",
            "Bài tập SQL: Truy vấn nâng cao (Deadline: 28/10 - Đã nộp)"
        ],
        "notifications": [
            "Chúc mừng sinh nhật! Bạn có voucher giảm giá 20% khóa học tiếp theo.",
            "Nhắc nhở: Tuần sau có bài kiểm tra giữa kỳ."
        ]
    },
    "SV002": {
        "name": "Trần Thị B",
        "grade": 5.0,
        "tuition": "Cảnh báo: Nợ 2.000.000đ (Hạn chót 30/10)",
        "schedule": "T3-T5-T7 (18:00 - 20:00) tại Phòng Lý thuyết A",
        "assignments": [
            "Bài tập Web: Cắt layout HTML/CSS (Deadline: 26/10 - Chưa làm)",
            "Đồ án cuối kỳ: Đăng ký đề tài (Hạn gấp)"
        ],
        "notifications": [
            "Cảnh báo học vụ: Bạn đã vắng 3 buổi liên tiếp.",
            "Thông báo đóng học phí đợt 2."
        ]
    },
    "SV003": {
        "name": "Phạm C",
        "grade": None,
        "tuition": "Đã cọc 1.000.000đ",
        "schedule": "Chờ xếp lớp Khai giảng ngày 01/11",
        "assignments": [],
        "notifications": [
            "Chào mừng học viên mới! Mời bạn đến nhận balo và áo thun tại quầy lễ tân."
        ]
    }
}