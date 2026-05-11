chapter = {
    "id": 1,
    "title": "Giới thiệu Omron ZEN",
    "icon": "🔌",
    "description": "Tổng quan về bộ điều khiển lập trình Omron ZEN, các model phổ biến, ưu điểm và ứng dụng trong công nghiệp.",
    "sections": [
        {
            "title": "Omron ZEN là gì?",
            "type": "theory",
            "content": """
<p><strong>Omron ZEN</strong> là dòng <em>Programmable Relay</em> (rơ-le lập trình được) do hãng Omron sản xuất. 
ZEN được thiết kế dạng "all-in-one" — tích hợp nhiều chức năng trong một thiết bị nhỏ gọn, bao gồm:</p>
<ul>
    <li><strong>Relay</strong> — thay thế nhiều relay trung gian</li>
    <li><strong>Timer</strong> — bộ định thì (On-Delay, Off-Delay, Weekly Timer)</li>
    <li><strong>Counter</strong> — bộ đếm lên/xuống</li>
    <li><strong>Time Switch</strong> — hẹn giờ theo tuần</li>
</ul>

<div class="note-box note-box--info">
    <div class="note-title">ℹ️ Lưu ý</div>
    ZEN không phải PLC đầy đủ chức năng — nó là <strong>Programmable Relay</strong>, phù hợp cho các ứng dụng đơn giản 
    như điều khiển đèn, quạt, bơm, cửa tự động, hệ thống chiếu sáng...
</div>
"""
        },
        {
            "title": "Sơ đồ tổng quan cấu trúc ZEN",
            "type": "diagram",
            "content": """
<div class="diagram-container">
    <svg viewBox="0 0 800 400" xmlns="http://www.w3.org/2000/svg" style="max-width:750px">
        <!-- Background -->
        <defs>
            <linearGradient id="zenGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#f97316;stop-opacity:0.1"/>
                <stop offset="100%" style="stop-color:#3b82f6;stop-opacity:0.1"/>
            </linearGradient>
        </defs>
        
        <!-- ZEN Unit Main Box -->
        <rect x="250" y="60" width="300" height="280" rx="16" fill="url(#zenGrad)" stroke="#f97316" stroke-width="2" class="hoverable"/>
        <text x="400" y="100" text-anchor="middle" fill="#f97316" font-size="18" font-weight="700" font-family="Inter, sans-serif">OMRON ZEN</text>
        <text x="400" y="125" text-anchor="middle" fill="#94a3b8" font-size="12" font-family="Inter, sans-serif">Programmable Relay</text>
        
        <!-- LCD Display -->
        <rect x="320" y="140" width="160" height="50" rx="6" fill="#0d1117" stroke="#3b82f6" stroke-width="1.5"/>
        <text x="400" y="162" text-anchor="middle" fill="#3b82f6" font-size="10" font-family="monospace">LCD DISPLAY</text>
        <text x="400" y="178" text-anchor="middle" fill="#06b6d4" font-size="9" font-family="monospace">RUN | I0 I1 I2 I3</text>
        
        <!-- Buttons -->
        <circle cx="340" cy="215" r="8" fill="none" stroke="#64748b" stroke-width="1.5"/>
        <text x="340" y="235" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">OK</text>
        <circle cx="380" cy="215" r="8" fill="none" stroke="#64748b" stroke-width="1.5"/>
        <text x="380" y="235" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">ESC</text>
        <circle cx="420" cy="215" r="8" fill="none" stroke="#64748b" stroke-width="1.5"/>
        <text x="420" y="235" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">▲</text>
        <circle cx="460" cy="215" r="8" fill="none" stroke="#64748b" stroke-width="1.5"/>
        <text x="460" y="235" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">▼</text>
        
        <!-- CPU Info -->
        <rect x="290" y="250" width="220" height="30" rx="6" fill="rgba(249,115,22,0.08)" stroke="rgba(249,115,22,0.2)" stroke-width="1"/>
        <text x="400" y="270" text-anchor="middle" fill="#f97316" font-size="11" font-family="Inter">CPU + Memory + I/O</text>
        
        <!-- Input Side -->
        <rect x="40" y="100" width="160" height="200" rx="12" fill="rgba(59,130,246,0.05)" stroke="#3b82f6" stroke-width="1.5" stroke-dasharray="6,3"/>
        <text x="120" y="130" text-anchor="middle" fill="#3b82f6" font-size="13" font-weight="600" font-family="Inter">ĐẦU VÀO (Input)</text>
        <text x="120" y="160" text-anchor="middle" fill="#94a3b8" font-size="11" font-family="Inter">I0 — Nút nhấn</text>
        <text x="120" y="180" text-anchor="middle" fill="#94a3b8" font-size="11" font-family="Inter">I1 — Cảm biến</text>
        <text x="120" y="200" text-anchor="middle" fill="#94a3b8" font-size="11" font-family="Inter">I2 — Công tắc</text>
        <text x="120" y="220" text-anchor="middle" fill="#94a3b8" font-size="11" font-family="Inter">I3 — Analog 0-10V</text>
        <text x="120" y="250" text-anchor="middle" fill="#64748b" font-size="10" font-family="Inter">6 Input (DC) hoặc</text>
        <text x="120" y="265" text-anchor="middle" fill="#64748b" font-size="10" font-family="Inter">12 Input (mở rộng)</text>
        
        <!-- Arrows Input → ZEN -->
        <line x1="200" y1="200" x2="250" y2="200" stroke="#3b82f6" stroke-width="2" marker-end="url(#arrowBlue)"/>
        
        <!-- Output Side -->
        <rect x="600" y="100" width="160" height="200" rx="12" fill="rgba(16,185,129,0.05)" stroke="#10b981" stroke-width="1.5" stroke-dasharray="6,3"/>
        <text x="680" y="130" text-anchor="middle" fill="#10b981" font-size="13" font-weight="600" font-family="Inter">ĐẦU RA (Output)</text>
        <text x="680" y="160" text-anchor="middle" fill="#94a3b8" font-size="11" font-family="Inter">Q0 — Đèn</text>
        <text x="680" y="180" text-anchor="middle" fill="#94a3b8" font-size="11" font-family="Inter">Q1 — Motor</text>
        <text x="680" y="200" text-anchor="middle" fill="#94a3b8" font-size="11" font-family="Inter">Q2 — Van điện từ</text>
        <text x="680" y="220" text-anchor="middle" fill="#94a3b8" font-size="11" font-family="Inter">Q3 — Còi báo</text>
        <text x="680" y="250" text-anchor="middle" fill="#64748b" font-size="10" font-family="Inter">4 Output (Relay)</text>
        <text x="680" y="265" text-anchor="middle" fill="#64748b" font-size="10" font-family="Inter">hoặc 8 (mở rộng)</text>
        
        <!-- Arrows ZEN → Output -->
        <line x1="550" y1="200" x2="600" y2="200" stroke="#10b981" stroke-width="2" marker-end="url(#arrowGreen)"/>
        
        <!-- Power Supply -->
        <rect x="320" y="355" width="160" height="30" rx="8" fill="rgba(245,158,11,0.08)" stroke="#f59e0b" stroke-width="1"/>
        <text x="400" y="375" text-anchor="middle" fill="#f59e0b" font-size="11" font-family="Inter">⚡ Nguồn: 12-24VDC / 100-240VAC</text>
        <line x1="400" y1="340" x2="400" y2="355" stroke="#f59e0b" stroke-width="1.5"/>
        
        <!-- Arrow markers -->
        <defs>
            <marker id="arrowBlue" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto">
                <polygon points="0 0, 10 3.5, 0 7" fill="#3b82f6"/>
            </marker>
            <marker id="arrowGreen" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto">
                <polygon points="0 0, 10 3.5, 0 7" fill="#10b981"/>
            </marker>
        </defs>
    </svg>
    <div class="diagram-caption">Hình 1.1 — Sơ đồ tổng quan cấu trúc Omron ZEN</div>
</div>
"""
        },
        {
            "title": "Các model phổ biến",
            "type": "theory",
            "content": """
<table>
    <thead>
        <tr>
            <th>Model</th>
            <th>Nguồn</th>
            <th>Input</th>
            <th>Output</th>
            <th>Ghi chú</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>ZEN-10C1AR-A-V2</strong></td>
            <td>100-240 VAC</td>
            <td>6 DC</td>
            <td>4 Relay</td>
            <td>Model phổ biến nhất</td>
        </tr>
        <tr>
            <td><strong>ZEN-10C1DR-D-V2</strong></td>
            <td>12-24 VDC</td>
            <td>6 DC</td>
            <td>4 Relay</td>
            <td>Có Analog Input</td>
        </tr>
        <tr>
            <td><strong>ZEN-10C4AR-A-V2</strong></td>
            <td>100-240 VAC</td>
            <td>6 DC</td>
            <td>4 Relay</td>
            <td>Có LCD lớn hơn</td>
        </tr>
        <tr>
            <td><strong>ZEN-20C1AR-A-V2</strong></td>
            <td>100-240 VAC</td>
            <td>12 DC</td>
            <td>8 Relay</td>
            <td>20 I/O, cho ứng dụng lớn</td>
        </tr>
        <tr>
            <td><strong>ZEN-8E1AR</strong></td>
            <td>—</td>
            <td>4 DC</td>
            <td>4 Relay</td>
            <td>Module mở rộng</td>
        </tr>
    </tbody>
</table>

<div class="note-box note-box--tip">
    <div class="note-title">💡 Mẹo chọn model</div>
    <ul>
        <li>Dùng AC (100-240V) khi có sẵn nguồn điện lưới</li>
        <li>Dùng DC (12-24V) khi cần <strong>Analog Input</strong> hoặc <strong>High-speed Counter</strong></li>
        <li>Mở rộng thêm module khi cần nhiều hơn 10 I/O (tối đa 44 I/O)</li>
    </ul>
</div>
"""
        },
        {
            "title": "Ưu điểm của ZEN",
            "type": "theory",
            "content": """
<div class="step-card">
    <div class="step-card__num">1</div>
    <div class="step-card__content">
        <div class="step-card__title">Nhỏ gọn — All-in-One</div>
        <div class="step-card__desc">Kích thước chỉ 70mm × 90mm, thay thế được nhiều relay, timer, counter riêng lẻ, tiết kiệm không gian tủ điện.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">2</div>
    <div class="step-card__content">
        <div class="step-card__title">Lập trình trực tiếp trên máy</div>
        <div class="step-card__desc">Có LCD và phím bấm tích hợp — bạn có thể viết chương trình ngay trên ZEN mà không cần máy tính.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">3</div>
    <div class="step-card__content">
        <div class="step-card__title">Phần mềm ZEN Support Software</div>
        <div class="step-card__desc">Hỗ trợ lập trình trên PC bằng giao diện Ladder trực quan, có mô phỏng (Simulation) để test trước khi nạp.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">4</div>
    <div class="step-card__content">
        <div class="step-card__title">Giá thành hợp lý</div>
        <div class="step-card__desc">Chi phí thấp hơn nhiều so với PLC (CP1E, CP2E), phù hợp cho ứng dụng nhỏ và vừa.</div>
    </div>
</div>
"""
        },
        {
            "title": "Ứng dụng điển hình",
            "type": "theory",
            "content": """
<ul>
    <li>🏭 <strong>Điều khiển đèn chiếu sáng</strong> — bật/tắt theo lịch, cảm biến ánh sáng</li>
    <li>🚪 <strong>Cửa tự động</strong> — điều khiển motor cửa, cảm biến vật cản</li>
    <li>💧 <strong>Hệ thống bơm nước</strong> — điều khiển theo mực nước, bảo vệ chạy khô</li>
    <li>🌡️ <strong>Điều khiển quạt/thông gió</strong> — theo nhiệt độ, hẹn giờ</li>
    <li>🔔 <strong>Hệ thống báo động</strong> — cảm biến ➜ còi + đèn cảnh báo</li>
    <li>🏗️ <strong>Băng tải đơn giản</strong> — khởi động/dừng, đếm sản phẩm</li>
</ul>
"""
        }
    ]
}
