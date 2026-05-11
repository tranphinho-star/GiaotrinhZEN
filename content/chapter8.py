chapter = {
    "id": 8,
    "title": "Analog Input & So sánh",
    "icon": "📊",
    "description": "Sử dụng đầu vào Analog 0-10V, lệnh so sánh (Compare) để điều khiển theo giá trị tương tự.",
    "sections": [
        {
            "title": "Analog Input trên ZEN",
            "type": "theory",
            "content": """
<p>Các model ZEN <strong>dùng nguồn DC</strong> (12-24VDC) hỗ trợ <strong>2 đầu vào Analog</strong>:</p>

<table>
    <thead><tr><th>Thông số</th><th>Giá trị</th></tr></thead>
    <tbody>
        <tr><td>Chân Analog</td><td>I4 và I5 (trên model DC)</td></tr>
        <tr><td>Dải điện áp</td><td>0 ~ 10 VDC</td></tr>
        <tr><td>Độ phân giải</td><td>8 bit (0 ~ 255)</td></tr>
        <tr><td>Thanh ghi</td><td>A0 (= I4) và A1 (= I5)</td></tr>
    </tbody>
</table>

<div class="note-box note-box--warning">
    <div class="note-title">⚠️ Chỉ model DC</div>
    <p>Chức năng Analog Input <strong>chỉ có trên model DC</strong> (ZEN-10C1DR, ZEN-20C1DR). 
    Model AC (ZEN-10C1AR) <strong>không có</strong> Analog Input.</p>
</div>
"""
        },
        {
            "title": "Sơ đồ kết nối Analog Input",
            "type": "diagram",
            "content": """
<div class="diagram-container">
    <svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" style="max-width:630px">
        <text x="325" y="22" text-anchor="middle" fill="#f1f5f9" font-size="13" font-weight="600" font-family="Inter">Kết nối cảm biến Analog → ZEN</text>
        
        <!-- Sensor -->
        <rect x="60" y="60" width="150" height="130" rx="10" fill="rgba(6,182,212,0.06)" stroke="#06b6d4" stroke-width="1.5"/>
        <text x="135" y="90" text-anchor="middle" fill="#06b6d4" font-size="12" font-weight="600" font-family="Inter">🌡️ Cảm biến</text>
        <text x="135" y="110" text-anchor="middle" fill="#94a3b8" font-size="10" font-family="Inter">Output: 0 ~ 10V</text>
        
        <!-- Sensor terminals -->
        <text x="135" y="140" text-anchor="middle" fill="#ef4444" font-size="10" font-weight="600" font-family="monospace">+V (Signal)</text>
        <text x="135" y="160" text-anchor="middle" fill="#3b82f6" font-size="10" font-weight="600" font-family="monospace">0V (GND)</text>
        <text x="135" y="180" text-anchor="middle" fill="#f59e0b" font-size="10" font-weight="600" font-family="monospace">+24V (Supply)</text>
        
        <!-- Wires -->
        <line x1="210" y1="135" x2="390" y2="100" stroke="#ef4444" stroke-width="2"/>
        <line x1="210" y1="155" x2="390" y2="155" stroke="#3b82f6" stroke-width="2"/>
        <line x1="210" y1="175" x2="390" y2="175" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="6,3"/>
        
        <!-- ZEN -->
        <rect x="390" y="60" width="200" height="150" rx="10" fill="rgba(249,115,22,0.06)" stroke="#f97316" stroke-width="1.5"/>
        <text x="490" y="85" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="Inter">ZEN (DC Model)</text>
        
        <!-- ZEN terminals -->
        <rect x="410" y="95" width="50" height="20" rx="3" fill="rgba(59,130,246,0.1)" stroke="#3b82f6" stroke-width="1"/>
        <text x="435" y="109" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I4</text>
        <text x="500" y="109" fill="#64748b" font-size="9" font-family="Inter">← Analog 0</text>
        
        <rect x="410" y="125" width="50" height="20" rx="3" fill="rgba(59,130,246,0.1)" stroke="#3b82f6" stroke-width="1"/>
        <text x="435" y="139" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I5</text>
        <text x="500" y="139" fill="#64748b" font-size="9" font-family="Inter">← Analog 1</text>
        
        <rect x="410" y="155" width="50" height="20" rx="3" fill="rgba(59,130,246,0.08)" stroke="#3b82f6" stroke-width="1"/>
        <text x="435" y="169" text-anchor="middle" fill="#3b82f6" font-size="10" font-weight="600" font-family="monospace">COM</text>
        
        <!-- Scale -->
        <rect x="60" y="210" width="530" height="30" rx="8" fill="rgba(255,255,255,0.02)" stroke="#334155" stroke-width="1"/>
        <text x="325" y="230" text-anchor="middle" fill="#94a3b8" font-size="10" font-family="Inter">0V = giá trị 0 (0%) ━━━━━━━━━━━━━━━━━━━━━━━━ 10V = giá trị 255 (100%)</text>
    </svg>
    <div class="diagram-caption">Hình 8.1 — Kết nối cảm biến Analog vào chân I4 (A0)</div>
</div>
"""
        },
        {
            "title": "Lệnh so sánh (Compare)",
            "type": "theory",
            "content": """
<p>Lệnh <strong>Compare</strong> cho phép so sánh giá trị Analog với 1 ngưỡng cài đặt:</p>

<table>
    <thead><tr><th>Lệnh</th><th>Ký hiệu</th><th>Ý nghĩa</th></tr></thead>
    <tbody>
        <tr><td>Lớn hơn</td><td><code>A0 &gt; SV</code></td><td>Output ON khi giá trị Analog > ngưỡng</td></tr>
        <tr><td>Nhỏ hơn</td><td><code>A0 &lt; SV</code></td><td>Output ON khi giá trị Analog < ngưỡng</td></tr>
        <tr><td>Bằng</td><td><code>A0 = SV</code></td><td>Output ON khi giá trị Analog = ngưỡng</td></tr>
        <tr><td>Trong khoảng</td><td><code>SV1 &lt; A0 &lt; SV2</code></td><td>Output ON khi giá trị nằm trong khoảng</td></tr>
    </tbody>
</table>

<p><strong>Ví dụ:</strong> Cảm biến nhiệt độ 0-100°C output 0-10V. Muốn bật quạt khi nhiệt độ > 40°C:</p>
<ul>
    <li>40°C = 40% = 40% × 255 ≈ <strong>102</strong></li>
    <li>Cài đặt: <code>A0 > 102</code> → Q0 (Quạt) ON</li>
</ul>
"""
        },
        {
            "title": "Ví dụ: Điều khiển quạt theo nhiệt độ",
            "type": "diagram",
            "content": """
<div class="diagram-container">
    <svg viewBox="0 0 650 160" xmlns="http://www.w3.org/2000/svg" style="max-width:630px">
        <text x="325" y="20" text-anchor="middle" fill="#f1f5f9" font-size="13" font-weight="600" font-family="Inter">Ladder: Bật quạt khi nhiệt độ > 40°C</text>
        
        <line x1="40" y1="35" x2="40" y2="130" stroke="#f97316" stroke-width="3"/>
        <line x1="590" y1="35" x2="590" y2="130" stroke="#f97316" stroke-width="3"/>
        
        <line x1="40" y1="80" x2="150" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Compare Block -->
        <rect x="150" y="55" width="180" height="50" rx="6" fill="rgba(6,182,212,0.08)" stroke="#06b6d4" stroke-width="2"/>
        <text x="240" y="75" text-anchor="middle" fill="#06b6d4" font-size="11" font-weight="700" font-family="monospace">CMP: A0 > 102</text>
        <text x="240" y="95" text-anchor="middle" fill="#67d6e8" font-size="9" font-family="monospace">(Nhiệt độ > 40°C)</text>
        
        <line x1="330" y1="80" x2="450" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Coil Q0 -->
        <circle cx="490" cy="80" r="18" fill="none" stroke="#10b981" stroke-width="2"/>
        <text x="490" y="85" text-anchor="middle" fill="#6ee7b7" font-size="11" font-weight="600" font-family="monospace">Q0</text>
        <text x="490" y="118" text-anchor="middle" fill="#64748b" font-size="9" font-family="Inter">(Quạt)</text>
        
        <line x1="508" y1="80" x2="590" y2="80" stroke="#94a3b8" stroke-width="2"/>
    </svg>
    <div class="diagram-caption">Hình 8.2 — So sánh Analog: bật quạt khi nhiệt độ vượt ngưỡng</div>
</div>

<div class="note-box note-box--tip">
    <div class="note-title">💡 Chống rung (Hysteresis)</div>
    <p>Để tránh output nhấp nháy khi giá trị dao động quanh ngưỡng, nên dùng <strong>2 ngưỡng</strong>:</p>
    <ul>
        <li>Bật quạt khi > 42°C (giá trị 107)</li>
        <li>Tắt quạt khi < 38°C (giá trị 97)</li>
    </ul>
    <p>Sử dụng mạch SET/RESET kết hợp 2 lệnh Compare để thực hiện.</p>
</div>
"""
        }
    ]
}
