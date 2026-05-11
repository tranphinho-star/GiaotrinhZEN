chapter = {
    "id": 10,
    "title": "Bài tập tổng hợp",
    "icon": "🎯",
    "description": "Tổng hợp các bài tập thực hành từ cơ bản đến nâng cao, áp dụng toàn bộ kiến thức đã học.",
    "sections": [
        {
            "title": "Tổng quan bài tập",
            "type": "theory",
            "content": """
<p>Chương này tổng hợp <strong>6 bài tập thực hành</strong> từ cơ bản đến nâng cao, áp dụng toàn bộ kiến thức 
từ Chương 1 đến Chương 9. Mỗi bài có yêu cầu chi tiết, gợi ý và sơ đồ Ladder tham khảo.</p>

<div class="note-box note-box--info">
    <div class="note-title">ℹ️ Hướng dẫn làm bài</div>
    <ol>
        <li>Đọc kỹ yêu cầu, xác định Input/Output cần dùng</li>
        <li>Vẽ sơ đồ Ladder trên giấy trước</li>
        <li>Nhập vào ZEN Support Software và mô phỏng</li>
        <li>Nạp xuống ZEN thật và kiểm tra</li>
    </ol>
</div>
"""
        },
        {
            "title": "Bài 1: Điều khiển đèn ON/OFF",
            "type": "exercise",
            "content": """
<div class="exercise-card">
    <div class="exercise-card__header">
        <span class="exercise-card__num">1</span>
        <span class="exercise-card__title">Điều khiển đèn bằng 1 nút nhấn</span>
        <span class="exercise-card__toggle">▼</span>
    </div>
    <div class="exercise-card__body">
        <div class="exercise-card__content">
            <p><strong>Độ khó:</strong> ⭐ Cơ bản</p>
            <p><strong>Yêu cầu:</strong></p>
            <ul>
                <li><strong>I0</strong> = Nút nhấn (NO)</li>
                <li><strong>Q0</strong> = Đèn</li>
            </ul>
            <p><strong>Hoạt động:</strong></p>
            <ul>
                <li>Nhấn I0 → Đèn Q0 sáng</li>
                <li>Thả I0 → Đèn Q0 tắt</li>
            </ul>
            <p><strong>Kiến thức cần:</strong> Chương 4 — Tiếp điểm NO cơ bản</p>
        </div>
    </div>
</div>
"""
        },
        {
            "title": "Bài 2: START/STOP Motor",
            "type": "exercise",
            "content": """
<div class="exercise-card">
    <div class="exercise-card__header">
        <span class="exercise-card__num">2</span>
        <span class="exercise-card__title">Điều khiển Motor bằng START/STOP + Đèn báo</span>
        <span class="exercise-card__toggle">▼</span>
    </div>
    <div class="exercise-card__body">
        <div class="exercise-card__content">
            <p><strong>Độ khó:</strong> ⭐⭐ Trung bình</p>
            <p><strong>Yêu cầu:</strong></p>
            <ul>
                <li><strong>I0</strong> = Nút START (NO)</li>
                <li><strong>I1</strong> = Nút STOP (NC — E-Stop)</li>
                <li><strong>Q0</strong> = Motor</li>
                <li><strong>Q1</strong> = Đèn xanh (Motor đang chạy)</li>
                <li><strong>Q2</strong> = Đèn đỏ (Motor đang dừng)</li>
            </ul>
            <p><strong>Hoạt động:</strong></p>
            <ol>
                <li>Nhấn START → Motor chạy, đèn xanh sáng, đèn đỏ tắt</li>
                <li>Nhấn STOP → Motor dừng, đèn xanh tắt, đèn đỏ sáng</li>
                <li>Ban đầu: Motor dừng, đèn đỏ sáng</li>
            </ol>
            <p><strong>Kiến thức cần:</strong> Chương 4 + Chương 7 (Mạch tự giữ)</p>
            
            <div class="note-box note-box--tip">
                <div class="note-title">💡 Gợi ý</div>
                <p>Dùng mạch tự giữ cho Q0 (Motor). Đèn đỏ Q2 dùng tiếp điểm NC của Q0.</p>
            </div>
        </div>
    </div>
</div>
"""
        },
        {
            "title": "Bài 3: Đèn tự tắt sau thời gian",
            "type": "exercise",
            "content": """
<div class="exercise-card">
    <div class="exercise-card__header">
        <span class="exercise-card__num">3</span>
        <span class="exercise-card__title">Đèn cầu thang — tự tắt sau 30 giây</span>
        <span class="exercise-card__toggle">▼</span>
    </div>
    <div class="exercise-card__body">
        <div class="exercise-card__content">
            <p><strong>Độ khó:</strong> ⭐⭐ Trung bình</p>
            <p><strong>Yêu cầu:</strong></p>
            <ul>
                <li><strong>I0</strong> = Nút nhấn tầng 1 (NO)</li>
                <li><strong>I1</strong> = Nút nhấn tầng 2 (NO)</li>
                <li><strong>Q0</strong> = Đèn cầu thang</li>
            </ul>
            <p><strong>Hoạt động:</strong></p>
            <ol>
                <li>Nhấn nút I0 hoặc I1 → Đèn Q0 sáng</li>
                <li>Sau 30 giây → Đèn tự tắt</li>
                <li>Nhấn lại nút trong khi đèn sáng → reset thời gian 30 giây</li>
            </ol>
            <p><strong>Kiến thức cần:</strong> Chương 4 (OR) + Chương 5 (Off-Delay Timer)</p>
        </div>
    </div>
</div>
"""
        },
        {
            "title": "Bài 4: Đếm sản phẩm + Báo đủ số",
            "type": "exercise",
            "content": """
<div class="exercise-card">
    <div class="exercise-card__header">
        <span class="exercise-card__num">4</span>
        <span class="exercise-card__title">Đếm sản phẩm trên băng tải</span>
        <span class="exercise-card__toggle">▼</span>
    </div>
    <div class="exercise-card__body">
        <div class="exercise-card__content">
            <p><strong>Độ khó:</strong> ⭐⭐⭐ Nâng cao</p>
            <p><strong>Yêu cầu:</strong></p>
            <ul>
                <li><strong>I0</strong> = Cảm biến quang (phát hiện sản phẩm)</li>
                <li><strong>I1</strong> = Nút Reset (đếm lại từ đầu)</li>
                <li><strong>Q0</strong> = Băng tải (Motor)</li>
                <li><strong>Q1</strong> = Còi báo (đủ 50 sản phẩm)</li>
            </ul>
            <p><strong>Hoạt động:</strong></p>
            <ol>
                <li>Khi bật nguồn → Băng tải chạy, bắt đầu đếm</li>
                <li>Cảm biến I0 phát hiện sản phẩm → Counter tăng 1</li>
                <li>Đếm đủ 50 → Còi kêu 3 giây, băng tải dừng</li>
                <li>Nhấn Reset I1 → Counter về 0, băng tải chạy lại</li>
            </ol>
            <p><strong>Kiến thức cần:</strong> Chương 5 (Timer) + Chương 6 (Counter) + Chương 7 (SET/RESET)</p>
        </div>
    </div>
</div>
"""
        },
        {
            "title": "Bài 5: Điều khiển 2 motor tuần tự",
            "type": "exercise",
            "content": """
<div class="exercise-card">
    <div class="exercise-card__header">
        <span class="exercise-card__num">5</span>
        <span class="exercise-card__title">Khởi động 2 motor tuần tự (Star-Delta concept)</span>
        <span class="exercise-card__toggle">▼</span>
    </div>
    <div class="exercise-card__body">
        <div class="exercise-card__content">
            <p><strong>Độ khó:</strong> ⭐⭐⭐ Nâng cao</p>
            <p><strong>Yêu cầu:</strong></p>
            <ul>
                <li><strong>I0</strong> = Nút START</li>
                <li><strong>I1</strong> = Nút STOP (NC)</li>
                <li><strong>Q0</strong> = Motor 1 (Bơm nước)</li>
                <li><strong>Q1</strong> = Motor 2 (Quạt làm mát)</li>
                <li><strong>Q2</strong> = Đèn báo hệ thống hoạt động</li>
            </ul>
            <p><strong>Hoạt động:</strong></p>
            <ol>
                <li>Nhấn START → Motor 1 khởi động ngay</li>
                <li>Sau <strong>5 giây</strong> → Motor 2 khởi động</li>
                <li>Đèn Q2 sáng khi cả 2 motor đều chạy</li>
                <li>Nhấn STOP → Tất cả dừng ngay lập tức</li>
            </ol>
            <p><strong>Kiến thức cần:</strong> Chương 5 (On-Delay Timer) + Chương 7 (Mạch tự giữ)</p>
            
            <div class="note-box note-box--tip">
                <div class="note-title">💡 Gợi ý</div>
                <p>Dùng mạch tự giữ cho Q0. Dùng On-Delay Timer 5 giây kích hoạt bằng Q0 để bật Q1. 
                Đèn Q2 dùng AND (Q0 AND Q1).</p>
            </div>
        </div>
    </div>
</div>
"""
        },
        {
            "title": "Bài 6: Hệ thống chiếu sáng tự động",
            "type": "exercise",
            "content": """
<div class="exercise-card">
    <div class="exercise-card__header">
        <span class="exercise-card__num">6</span>
        <span class="exercise-card__title">Hệ thống chiếu sáng nhà xưởng (Weekly Timer + Analog)</span>
        <span class="exercise-card__toggle">▼</span>
    </div>
    <div class="exercise-card__body">
        <div class="exercise-card__content">
            <p><strong>Độ khó:</strong> ⭐⭐⭐⭐ Nâng cao+</p>
            <p><strong>Yêu cầu (model DC):</strong></p>
            <ul>
                <li><strong>I0</strong> = Nút ON thủ công</li>
                <li><strong>I1</strong> = Nút OFF thủ công</li>
                <li><strong>I4 (A0)</strong> = Cảm biến ánh sáng (0-10V)</li>
                <li><strong>W#0</strong> = Weekly Timer: Thứ 2~6, 6:00~18:00</li>
                <li><strong>Q0</strong> = Đèn chiếu sáng chính</li>
                <li><strong>Q1</strong> = Đèn chiếu sáng phụ (khi trời tối)</li>
            </ul>
            <p><strong>Hoạt động:</strong></p>
            <ol>
                <li><strong>Tự động:</strong> Weekly Timer bật đèn chính Q0 theo lịch (T2~T6, 6h~18h)</li>
                <li><strong>Cảm biến:</strong> Nếu ánh sáng yếu (A0 < 80) → bật thêm đèn phụ Q1</li>
                <li><strong>Thủ công:</strong> Có thể bật/tắt bằng I0/I1 bất kỳ lúc nào</li>
            </ol>
            <p><strong>Kiến thức cần:</strong> Tất cả chương (1~9)</p>
            
            <div class="note-box note-box--warning">
                <div class="note-title">⚠️ Bài này cần model DC</div>
                <p>Chức năng Analog Input chỉ có trên model DC (ZEN-10C1DR). Nếu dùng model AC, 
                bỏ phần cảm biến và chỉ dùng Weekly Timer + thủ công.</p>
            </div>
        </div>
    </div>
</div>
"""
        },
        {
            "title": "Tổng kết khóa học",
            "type": "theory",
            "content": """
<div class="note-box note-box--tip">
    <div class="note-title">🎉 Chúc mừng hoàn thành!</div>
    <p>Bạn đã hoàn thành toàn bộ giáo trình Omron ZEN. Tóm tắt những gì đã học:</p>
</div>

<table>
    <thead><tr><th>Chương</th><th>Nội dung</th><th>Kỹ năng đạt được</th></tr></thead>
    <tbody>
        <tr><td>1-3</td><td>Phần cứng & Thao tác</td><td>Biết đấu nối, thao tác menu LCD</td></tr>
        <tr><td>4</td><td>Ladder Logic cơ bản</td><td>Viết mạch NO, NC, AND, OR</td></tr>
        <tr><td>5</td><td>Timer</td><td>Dùng Timer On/Off-Delay, Weekly</td></tr>
        <tr><td>6</td><td>Counter</td><td>Đếm sản phẩm, chu kỳ</td></tr>
        <tr><td>7</td><td>SET/RESET</td><td>Tạo mạch tự giữ START/STOP</td></tr>
        <tr><td>8</td><td>Analog</td><td>Đọc cảm biến, so sánh ngưỡng</td></tr>
        <tr><td>9</td><td>ZEN Support</td><td>Lập trình trên PC, mô phỏng, nạp</td></tr>
        <tr><td>10</td><td>Bài tập</td><td>Áp dụng tổng hợp kiến thức</td></tr>
    </tbody>
</table>

<div class="step-card">
    <div class="step-card__num">📌</div>
    <div class="step-card__content">
        <div class="step-card__title">Bước tiếp theo</div>
        <div class="step-card__desc">Thực hành trên ZEN thật, tham khảo thêm file PDF tài liệu gốc tại folder pdfs/, 
        và tìm hiểu các dòng PLC nâng cao hơn như Omron CP2E, CJ2M.</div>
    </div>
</div>
"""
        }
    ]
}
