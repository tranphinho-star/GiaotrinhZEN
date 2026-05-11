chapter = {
    "id": 5,
    "title": "Timer (Bộ định thì)",
    "icon": "⏱️",
    "description": "Sử dụng các loại Timer trong ZEN: On-Delay, Off-Delay, Weekly Timer và cách cài đặt thời gian.",
    "sections": [
        {
            "title": "Các loại Timer trong ZEN",
            "type": "theory",
            "content": """
<p>ZEN hỗ trợ <strong>16 Timer</strong> (T#0 ~ T#f) với các chế độ:</p>

<table>
    <thead>
        <tr><th>Loại Timer</th><th>Ký hiệu</th><th>Mô tả</th></tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>On-Delay Timer</strong></td>
            <td>TON</td>
            <td>Đầu ra ON sau khi Input ON một khoảng thời gian cài đặt</td>
        </tr>
        <tr>
            <td><strong>Off-Delay Timer</strong></td>
            <td>TOFF</td>
            <td>Đầu ra ON ngay, nhưng OFF chậm sau khi Input OFF</td>
        </tr>
        <tr>
            <td><strong>One-Shot Timer</strong></td>
            <td>TSHOT</td>
            <td>Đầu ra ON trong khoảng thời gian cố định, sau đó tự tắt</td>
        </tr>
        <tr>
            <td><strong>Flicker Timer</strong></td>
            <td>TFLK</td>
            <td>Đầu ra nhấp nháy ON/OFF liên tục</td>
        </tr>
        <tr>
            <td><strong>Weekly Timer</strong></td>
            <td>W#</td>
            <td>Hẹn giờ theo ngày trong tuần</td>
        </tr>
    </tbody>
</table>

<p>Phạm vi thời gian: <strong>0.1 giây ~ 99 giờ 59 phút</strong></p>
"""
        },
        {
            "title": "On-Delay Timer (TON)",
            "type": "diagram",
            "content": """
<p><strong>On-Delay Timer</strong>: Khi Input ON → bắt đầu đếm thời gian → khi hết thời gian → Output ON.</p>

<div class="diagram-container">
    <svg viewBox="0 0 700 300" xmlns="http://www.w3.org/2000/svg" style="max-width:680px">
        <!-- Ladder Diagram -->
        <text x="350" y="22" text-anchor="middle" fill="#f1f5f9" font-size="13" font-weight="600" font-family="Inter">Sơ đồ Ladder — On-Delay Timer</text>
        
        <line x1="50" y1="40" x2="50" y2="110" stroke="#f97316" stroke-width="3"/>
        <line x1="600" y1="40" x2="600" y2="110" stroke="#f97316" stroke-width="3"/>
        
        <!-- Rung 1: I0 → T#0 -->
        <line x1="50" y1="70" x2="150" y2="70" stroke="#94a3b8" stroke-width="2"/>
        <line x1="150" y1="50" x2="150" y2="90" stroke="#3b82f6" stroke-width="2"/>
        <line x1="190" y1="50" x2="190" y2="90" stroke="#3b82f6" stroke-width="2"/>
        <text x="170" y="45" text-anchor="middle" fill="#60a5fa" font-size="12" font-weight="600" font-family="monospace">I0</text>
        <line x1="190" y1="70" x2="350" y2="70" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Timer Block -->
        <rect x="350" y="50" width="120" height="40" rx="6" fill="rgba(6,182,212,0.1)" stroke="#06b6d4" stroke-width="2"/>
        <text x="410" y="67" text-anchor="middle" fill="#06b6d4" font-size="10" font-weight="700" font-family="monospace">T#0 TON</text>
        <text x="410" y="82" text-anchor="middle" fill="#67d6e8" font-size="9" font-family="monospace">5.0 sec</text>
        
        <line x1="470" y1="70" x2="600" y2="70" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Timing Diagram -->
        <text x="350" y="145" text-anchor="middle" fill="#f1f5f9" font-size="13" font-weight="600" font-family="Inter">Biểu đồ thời gian</text>
        
        <!-- Input Signal -->
        <text x="70" y="175" fill="#3b82f6" font-size="11" font-weight="600" font-family="Inter">I0 (Input)</text>
        <line x1="150" y1="190" x2="250" y2="190" stroke="#3b82f6" stroke-width="2"/>
        <line x1="250" y1="190" x2="250" y2="170" stroke="#3b82f6" stroke-width="2"/>
        <line x1="250" y1="170" x2="450" y2="170" stroke="#3b82f6" stroke-width="2"/>
        <line x1="450" y1="170" x2="450" y2="190" stroke="#3b82f6" stroke-width="2"/>
        <line x1="450" y1="190" x2="600" y2="190" stroke="#3b82f6" stroke-width="2"/>
        
        <!-- Timer Output -->
        <text x="70" y="235" fill="#06b6d4" font-size="11" font-weight="600" font-family="Inter">T#0 (Timer)</text>
        <line x1="150" y1="250" x2="350" y2="250" stroke="#06b6d4" stroke-width="2"/>
        <line x1="350" y1="250" x2="350" y2="230" stroke="#06b6d4" stroke-width="2"/>
        <line x1="350" y1="230" x2="450" y2="230" stroke="#06b6d4" stroke-width="2"/>
        <line x1="450" y1="230" x2="450" y2="250" stroke="#06b6d4" stroke-width="2"/>
        <line x1="450" y1="250" x2="600" y2="250" stroke="#06b6d4" stroke-width="2"/>
        
        <!-- Delay annotation -->
        <line x1="250" y1="200" x2="250" y2="260" stroke="#f59e0b" stroke-width="1" stroke-dasharray="4,3"/>
        <line x1="350" y1="200" x2="350" y2="260" stroke="#f59e0b" stroke-width="1" stroke-dasharray="4,3"/>
        
        <line x1="260" y1="270" x2="340" y2="270" stroke="#f59e0b" stroke-width="1.5"/>
        <polygon points="260,267 260,273 252,270" fill="#f59e0b"/>
        <polygon points="340,267 340,273 348,270" fill="#f59e0b"/>
        <text x="300" y="285" text-anchor="middle" fill="#f59e0b" font-size="10" font-weight="600" font-family="Inter">5.0 giây</text>
        
        <!-- Labels -->
        <text x="300" y="163" fill="#64748b" font-size="9" font-family="Inter">ON</text>
        <text x="200" y="198" fill="#64748b" font-size="9" font-family="Inter">OFF</text>
    </svg>
    <div class="diagram-caption">Hình 5.1 — On-Delay Timer: Output ON sau 5 giây kể từ khi Input ON</div>
</div>
"""
        },
        {
            "title": "Off-Delay Timer (TOFF)",
            "type": "diagram",
            "content": """
<p><strong>Off-Delay Timer</strong>: Khi Input ON → Output ON ngay. Khi Input OFF → đếm thời gian → hết giờ → Output OFF.</p>

<div class="diagram-container">
    <svg viewBox="0 0 700 250" xmlns="http://www.w3.org/2000/svg" style="max-width:680px">
        <text x="350" y="22" text-anchor="middle" fill="#f1f5f9" font-size="13" font-weight="600" font-family="Inter">Biểu đồ thời gian — Off-Delay Timer</text>
        
        <!-- Input Signal -->
        <text x="70" y="65" fill="#3b82f6" font-size="11" font-weight="600" font-family="Inter">Input</text>
        <line x1="150" y1="80" x2="220" y2="80" stroke="#3b82f6" stroke-width="2"/>
        <line x1="220" y1="80" x2="220" y2="60" stroke="#3b82f6" stroke-width="2"/>
        <line x1="220" y1="60" x2="380" y2="60" stroke="#3b82f6" stroke-width="2"/>
        <line x1="380" y1="60" x2="380" y2="80" stroke="#3b82f6" stroke-width="2"/>
        <line x1="380" y1="80" x2="600" y2="80" stroke="#3b82f6" stroke-width="2"/>
        
        <!-- Timer Output -->
        <text x="70" y="135" fill="#10b981" font-size="11" font-weight="600" font-family="Inter">Output</text>
        <line x1="150" y1="150" x2="220" y2="150" stroke="#10b981" stroke-width="2"/>
        <line x1="220" y1="150" x2="220" y2="130" stroke="#10b981" stroke-width="2"/>
        <line x1="220" y1="130" x2="480" y2="130" stroke="#10b981" stroke-width="2"/>
        <line x1="480" y1="130" x2="480" y2="150" stroke="#10b981" stroke-width="2"/>
        <line x1="480" y1="150" x2="600" y2="150" stroke="#10b981" stroke-width="2"/>
        
        <!-- Delay annotation -->
        <line x1="380" y1="90" x2="380" y2="165" stroke="#f59e0b" stroke-width="1" stroke-dasharray="4,3"/>
        <line x1="480" y1="90" x2="480" y2="165" stroke="#f59e0b" stroke-width="1" stroke-dasharray="4,3"/>
        
        <line x1="390" y1="175" x2="470" y2="175" stroke="#f59e0b" stroke-width="1.5"/>
        <polygon points="390,172 390,178 382,175" fill="#f59e0b"/>
        <polygon points="470,172 470,178 478,175" fill="#f59e0b"/>
        <text x="430" y="195" text-anchor="middle" fill="#f59e0b" font-size="10" font-weight="600" font-family="Inter">Delay Time</text>
        
        <!-- Labels -->
        <text x="220" y="55" fill="#64748b" font-size="9" font-family="Inter">ON ngay</text>
        <text x="420" y="55" fill="#64748b" font-size="9" font-family="Inter">Input OFF</text>
        <text x="490" y="125" fill="#64748b" font-size="9" font-family="Inter">OFF sau delay</text>
    </svg>
    <div class="diagram-caption">Hình 5.2 — Off-Delay Timer: Output OFF sau khoảng delay khi Input OFF</div>
</div>

<div class="note-box note-box--tip">
    <div class="note-title">💡 Ứng dụng Off-Delay</div>
    <ul>
        <li><strong>Quạt thông gió:</strong> tiếp tục chạy 5 phút sau khi tắt thiết bị chính</li>
        <li><strong>Đèn hành lang:</strong> tắt sau 30 giây khi không còn cảm biến phát hiện</li>
    </ul>
</div>
"""
        },
        {
            "title": "Weekly Timer",
            "type": "theory",
            "content": """
<p>ZEN có <strong>16 Weekly Timer</strong> (W#0 ~ W#f), cho phép hẹn giờ theo ngày trong tuần:</p>

<table>
    <thead>
        <tr><th>Thông số</th><th>Mô tả</th></tr>
    </thead>
    <tbody>
        <tr><td>Ngày</td><td>Chọn từ Mon ~ Sun (có thể chọn nhiều ngày)</td></tr>
        <tr><td>Giờ bật (ON)</td><td>HH:MM — giờ bắt đầu kích hoạt</td></tr>
        <tr><td>Giờ tắt (OFF)</td><td>HH:MM — giờ tắt</td></tr>
    </tbody>
</table>

<div class="note-box note-box--info">
    <div class="note-title">ℹ️ Ví dụ ứng dụng</div>
    <ul>
        <li><strong>Đèn chiếu sáng nhà xưởng:</strong> Bật 6:00 ~ 18:00 từ Thứ 2 đến Thứ 7</li>
        <li><strong>Bơm tưới cây:</strong> Bật 5:30 ~ 6:00 hàng ngày</li>
        <li><strong>Hệ thống quảng cáo:</strong> Bật 8:00 ~ 22:00 mỗi ngày</li>
    </ul>
</div>
"""
        },
        {
            "title": "Cách cài đặt Timer trên ZEN",
            "type": "theory",
            "content": """
<div class="step-card">
    <div class="step-card__num">1</div>
    <div class="step-card__content">
        <div class="step-card__title">Chuyển sang chế độ STOP</div>
        <div class="step-card__desc">Nhấn giữ OK + ▲ (3 giây) để dừng chương trình.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">2</div>
    <div class="step-card__content">
        <div class="step-card__title">Vào PROGRAM → Edit</div>
        <div class="step-card__desc">Nhấn OK → chọn PROGRAM → Edit ở dòng cần thêm Timer.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">3</div>
    <div class="step-card__content">
        <div class="step-card__title">Chọn Input → Timer Block</div>
        <div class="step-card__desc">Thêm tiếp điểm Input (I0~I5), sau đó chọn Output là Timer (T#0~T#f).</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">4</div>
    <div class="step-card__content">
        <div class="step-card__title">Cài đặt thời gian</div>
        <div class="step-card__desc">Chọn loại Timer (TON/TOFF), nhập thời gian delay bằng phím ▲/▼, nhấn OK xác nhận.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">5</div>
    <div class="step-card__content">
        <div class="step-card__title">Chuyển sang RUN</div>
        <div class="step-card__desc">Nhấn giữ OK + ▲ (3 giây) để chạy chương trình, kiểm tra Timer hoạt động.</div>
    </div>
</div>
"""
        }
    ]
}
