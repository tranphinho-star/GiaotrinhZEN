chapter = {
    "id": 2,
    "title": "Phần cứng & Đấu nối",
    "icon": "🔧",
    "description": "Tìm hiểu chi tiết phần cứng ZEN: nguồn cấp, đầu vào/ra, sơ đồ đấu dây và module mở rộng.",
    "sections": [
        {
            "title": "Cấu tạo phần cứng ZEN-10C1AR-A-V2",
            "type": "theory",
            "content": """
<p>ZEN-10C1AR-A-V2 là model 10 I/O (6 Input + 4 Output) phổ biến nhất. Các thành phần chính:</p>

<table>
    <thead>
        <tr><th>Thành phần</th><th>Mô tả</th></tr>
    </thead>
    <tbody>
        <tr><td>Đầu vào (Input)</td><td>I0 ~ I5: 6 đầu vào DC, tín hiệu 24VDC</td></tr>
        <tr><td>Đầu ra (Output)</td><td>Q0 ~ Q3: 4 đầu ra Relay (250VAC/8A)</td></tr>
        <tr><td>Nguồn cấp</td><td>100 ~ 240 VAC, 50/60 Hz</td></tr>
        <tr><td>Màn hình LCD</td><td>4 dòng, hiển thị trạng thái I/O và chương trình</td></tr>
        <tr><td>Phím bấm</td><td>4 phím: OK, ESC, ▲, ▼</td></tr>
        <tr><td>Cổng kết nối</td><td>Connector cable cho ZEN Support Software</td></tr>
        <tr><td>Kích thước</td><td>70mm (W) × 90mm (H) × 56mm (D)</td></tr>
    </tbody>
</table>
"""
        },
        {
            "title": "Sơ đồ chân — ZEN-10C1AR-A-V2",
            "type": "diagram",
            "content": """
<div class="diagram-container">
    <svg viewBox="0 0 700 500" xmlns="http://www.w3.org/2000/svg" style="max-width:680px">
        <!-- ZEN Unit Body -->
        <rect x="150" y="40" width="400" height="420" rx="12" fill="rgba(249,115,22,0.04)" stroke="#f97316" stroke-width="2"/>
        <text x="350" y="75" text-anchor="middle" fill="#f97316" font-size="16" font-weight="700" font-family="Inter">ZEN-10C1AR-A-V2</text>
        
        <!-- Power Supply Section (Top) -->
        <rect x="180" y="90" width="340" height="55" rx="8" fill="rgba(245,158,11,0.06)" stroke="#f59e0b" stroke-width="1"/>
        <text x="350" y="110" text-anchor="middle" fill="#f59e0b" font-size="12" font-weight="600" font-family="Inter">NGUỒN CẤP — 100~240 VAC</text>
        
        <!-- Power terminals -->
        <rect x="220" y="120" width="50" height="18" rx="3" fill="rgba(245,158,11,0.15)" stroke="#f59e0b" stroke-width="1"/>
        <text x="245" y="133" text-anchor="middle" fill="#f59e0b" font-size="10" font-weight="600" font-family="monospace">L</text>
        <rect x="290" y="120" width="50" height="18" rx="3" fill="rgba(245,158,11,0.15)" stroke="#f59e0b" stroke-width="1"/>
        <text x="315" y="133" text-anchor="middle" fill="#f59e0b" font-size="10" font-weight="600" font-family="monospace">N</text>
        <rect x="360" y="120" width="50" height="18" rx="3" fill="rgba(16,185,129,0.15)" stroke="#10b981" stroke-width="1"/>
        <text x="385" y="133" text-anchor="middle" fill="#10b981" font-size="10" font-weight="600" font-family="monospace">GND</text>
        
        <!-- Input Section (Left) -->
        <rect x="180" y="160" width="150" height="220" rx="8" fill="rgba(59,130,246,0.04)" stroke="#3b82f6" stroke-width="1"/>
        <text x="255" y="183" text-anchor="middle" fill="#3b82f6" font-size="12" font-weight="600" font-family="Inter">INPUTS (DC)</text>
        
        <!-- Input terminals -->
        <rect x="195" y="195" width="40" height="22" rx="3" fill="rgba(59,130,246,0.1)" stroke="#3b82f6" stroke-width="1" class="hoverable"/>
        <text x="215" y="210" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I0</text>
        <rect x="195" y="225" width="40" height="22" rx="3" fill="rgba(59,130,246,0.1)" stroke="#3b82f6" stroke-width="1" class="hoverable"/>
        <text x="215" y="240" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I1</text>
        <rect x="195" y="255" width="40" height="22" rx="3" fill="rgba(59,130,246,0.1)" stroke="#3b82f6" stroke-width="1" class="hoverable"/>
        <text x="215" y="270" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I2</text>
        <rect x="195" y="285" width="40" height="22" rx="3" fill="rgba(59,130,246,0.1)" stroke="#3b82f6" stroke-width="1" class="hoverable"/>
        <text x="215" y="300" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I3</text>
        <rect x="195" y="315" width="40" height="22" rx="3" fill="rgba(59,130,246,0.1)" stroke="#3b82f6" stroke-width="1" class="hoverable"/>
        <text x="215" y="330" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I4</text>
        <rect x="195" y="345" width="40" height="22" rx="3" fill="rgba(59,130,246,0.1)" stroke="#3b82f6" stroke-width="1" class="hoverable"/>
        <text x="215" y="360" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I5</text>
        
        <!-- COM terminal -->
        <rect x="260" y="300" width="55" height="22" rx="3" fill="rgba(59,130,246,0.08)" stroke="#3b82f6" stroke-width="1"/>
        <text x="287" y="315" text-anchor="middle" fill="#3b82f6" font-size="10" font-weight="600" font-family="monospace">COM</text>
        
        <!-- Output Section (Right) -->
        <rect x="370" y="160" width="150" height="220" rx="8" fill="rgba(16,185,129,0.04)" stroke="#10b981" stroke-width="1"/>
        <text x="445" y="183" text-anchor="middle" fill="#10b981" font-size="12" font-weight="600" font-family="Inter">OUTPUTS (Relay)</text>
        
        <!-- Output terminals -->
        <rect x="465" y="205" width="40" height="22" rx="3" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="1" class="hoverable"/>
        <text x="485" y="220" text-anchor="middle" fill="#6ee7b7" font-size="10" font-weight="600" font-family="monospace">Q0</text>
        <rect x="465" y="245" width="40" height="22" rx="3" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="1" class="hoverable"/>
        <text x="485" y="260" text-anchor="middle" fill="#6ee7b7" font-size="10" font-weight="600" font-family="monospace">Q1</text>
        <rect x="465" y="285" width="40" height="22" rx="3" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="1" class="hoverable"/>
        <text x="485" y="300" text-anchor="middle" fill="#6ee7b7" font-size="10" font-weight="600" font-family="monospace">Q2</text>
        <rect x="465" y="325" width="40" height="22" rx="3" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="1" class="hoverable"/>
        <text x="485" y="340" text-anchor="middle" fill="#6ee7b7" font-size="10" font-weight="600" font-family="monospace">Q3</text>
        
        <!-- COM for outputs -->
        <rect x="385" y="255" width="60" height="22" rx="3" fill="rgba(16,185,129,0.08)" stroke="#10b981" stroke-width="1"/>
        <text x="415" y="270" text-anchor="middle" fill="#10b981" font-size="9" font-weight="600" font-family="monospace">COM0</text>
        <rect x="385" y="315" width="60" height="22" rx="3" fill="rgba(16,185,129,0.08)" stroke="#10b981" stroke-width="1"/>
        <text x="415" y="330" text-anchor="middle" fill="#10b981" font-size="9" font-weight="600" font-family="monospace">COM1</text>
        
        <!-- Expansion Port -->
        <rect x="180" y="395" width="340" height="40" rx="8" fill="rgba(168,85,247,0.05)" stroke="#a855f7" stroke-width="1"/>
        <text x="350" y="420" text-anchor="middle" fill="#a855f7" font-size="11" font-family="Inter">🔗 Cổng mở rộng (Expansion Port) — Kết nối ZEN-8E1xx</text>
        
        <!-- External labels -->
        <text x="80" y="270" text-anchor="middle" fill="#3b82f6" font-size="11" font-weight="600" font-family="Inter">Thiết bị</text>
        <text x="80" y="285" text-anchor="middle" fill="#3b82f6" font-size="11" font-family="Inter">đầu vào</text>
        <line x1="120" y1="275" x2="193" y2="275" stroke="#3b82f6" stroke-width="1" stroke-dasharray="4,3"/>
        
        <text x="620" y="270" text-anchor="middle" fill="#10b981" font-size="11" font-weight="600" font-family="Inter">Thiết bị</text>
        <text x="620" y="285" text-anchor="middle" fill="#10b981" font-size="11" font-family="Inter">đầu ra</text>
        <line x1="507" y1="275" x2="580" y2="275" stroke="#10b981" stroke-width="1" stroke-dasharray="4,3"/>
    </svg>
    <div class="diagram-caption">Hình 2.1 — Sơ đồ chân ZEN-10C1AR-A-V2</div>
</div>
"""
        },
        {
            "title": "Cách đấu nối đầu vào (Input Wiring)",
            "type": "diagram",
            "content": """
<p>Đầu vào DC của ZEN sử dụng kiểu <strong>Sink Input</strong> (NPN). Các bước đấu nối:</p>

<div class="diagram-container">
    <svg viewBox="0 0 650 300" xmlns="http://www.w3.org/2000/svg" style="max-width:630px">
        <!-- Title -->
        <text x="325" y="25" text-anchor="middle" fill="#f1f5f9" font-size="14" font-weight="600" font-family="Inter">Sơ đồ đấu nối đầu vào — Sink (NPN)</text>
        
        <!-- Power Supply 24VDC -->
        <rect x="30" y="60" width="100" height="50" rx="6" fill="rgba(245,158,11,0.08)" stroke="#f59e0b" stroke-width="1.5"/>
        <text x="80" y="82" text-anchor="middle" fill="#f59e0b" font-size="11" font-weight="600" font-family="Inter">24 VDC</text>
        <text x="80" y="98" text-anchor="middle" fill="#f59e0b" font-size="10" font-family="Inter">Power Supply</text>
        
        <!-- +24V line -->
        <line x1="130" y1="75" x2="200" y2="75" stroke="#ef4444" stroke-width="2"/>
        <text x="165" y="68" text-anchor="middle" fill="#ef4444" font-size="10" font-weight="600" font-family="monospace">+24V</text>
        
        <!-- 0V line -->
        <line x1="130" y1="95" x2="200" y2="95" stroke="#3b82f6" stroke-width="2"/>
        <line x1="200" y1="95" x2="200" y2="260" stroke="#3b82f6" stroke-width="2"/>
        <text x="165" y="108" text-anchor="middle" fill="#3b82f6" font-size="10" font-weight="600" font-family="monospace">0V</text>
        
        <!-- Switch 1 (I0) -->
        <line x1="200" y1="75" x2="300" y2="75" stroke="#ef4444" stroke-width="1.5"/>
        <line x1="300" y1="75" x2="300" y2="120" stroke="#ef4444" stroke-width="1.5"/>
        <!-- Switch symbol -->
        <circle cx="300" cy="130" r="4" fill="none" stroke="#f1f5f9" stroke-width="1.5"/>
        <line x1="300" y1="134" x2="320" y2="145" stroke="#f1f5f9" stroke-width="1.5"/>
        <circle cx="300" cy="155" r="4" fill="none" stroke="#f1f5f9" stroke-width="1.5"/>
        <text x="330" y="142" fill="#94a3b8" font-size="10" font-family="Inter">Nút nhấn</text>
        <line x1="300" y1="159" x2="300" y2="180" stroke="#ef4444" stroke-width="1.5"/>
        
        <!-- Switch 2 (I1) -->
        <line x1="200" y1="75" x2="430" y2="75" stroke="#ef4444" stroke-width="1.5"/>
        <line x1="430" y1="75" x2="430" y2="120" stroke="#ef4444" stroke-width="1.5"/>
        <circle cx="430" cy="130" r="4" fill="none" stroke="#f1f5f9" stroke-width="1.5"/>
        <line x1="430" y1="134" x2="450" y2="145" stroke="#f1f5f9" stroke-width="1.5"/>
        <circle cx="430" cy="155" r="4" fill="none" stroke="#f1f5f9" stroke-width="1.5"/>
        <text x="460" y="142" fill="#94a3b8" font-size="10" font-family="Inter">Cảm biến</text>
        <line x1="430" y1="159" x2="430" y2="180" stroke="#ef4444" stroke-width="1.5"/>
        
        <!-- ZEN Input Box -->
        <rect x="230" y="180" width="280" height="80" rx="8" fill="rgba(59,130,246,0.06)" stroke="#3b82f6" stroke-width="1.5"/>
        <text x="370" y="205" text-anchor="middle" fill="#3b82f6" font-size="12" font-weight="600" font-family="Inter">ZEN — INPUT</text>
        
        <!-- Input terminals -->
        <rect x="280" y="220" width="30" height="16" rx="2" fill="rgba(59,130,246,0.15)" stroke="#3b82f6" stroke-width="1"/>
        <text x="295" y="232" text-anchor="middle" fill="#60a5fa" font-size="9" font-weight="600" font-family="monospace">I0</text>
        <line x1="295" y1="180" x2="295" y2="220" stroke="#3b82f6" stroke-width="1.5" stroke-dasharray="4,2"/>
        
        <rect x="410" y="220" width="30" height="16" rx="2" fill="rgba(59,130,246,0.15)" stroke="#3b82f6" stroke-width="1"/>
        <text x="425" y="232" text-anchor="middle" fill="#60a5fa" font-size="9" font-weight="600" font-family="monospace">I1</text>
        <line x1="425" y1="180" x2="425" y2="220" stroke="#3b82f6" stroke-width="1.5" stroke-dasharray="4,2"/>
        
        <!-- COM terminal -->
        <rect x="340" y="220" width="40" height="16" rx="2" fill="rgba(59,130,246,0.1)" stroke="#3b82f6" stroke-width="1"/>
        <text x="360" y="232" text-anchor="middle" fill="#3b82f6" font-size="9" font-weight="600" font-family="monospace">COM</text>
        
        <!-- COM to 0V -->
        <line x1="360" y1="236" x2="360" y2="260" stroke="#3b82f6" stroke-width="1.5"/>
        <line x1="200" y1="260" x2="360" y2="260" stroke="#3b82f6" stroke-width="1.5"/>
    </svg>
    <div class="diagram-caption">Hình 2.2 — Sơ đồ đấu nối đầu vào (Sink/NPN)</div>
</div>

<div class="note-box note-box--warning">
    <div class="note-title">⚠️ Lưu ý khi đấu nối</div>
    <ul>
        <li>Luôn nối <strong>COM</strong> về <strong>0V</strong> (GND) của nguồn 24VDC</li>
        <li>Tín hiệu Input cần điện áp <strong>+24VDC</strong> để kích hoạt</li>
        <li>Với model AC: đầu vào vẫn là DC 24V (cần nguồn DC riêng cho input)</li>
    </ul>
</div>
"""
        },
        {
            "title": "Cách đấu nối đầu ra (Output Wiring)",
            "type": "theory",
            "content": """
<p>Đầu ra ZEN dạng <strong>Relay Contact</strong> — có thể đóng/ngắt cả tải AC lẫn DC:</p>
<ul>
    <li><strong>Điện áp tối đa:</strong> 250 VAC / 30 VDC</li>
    <li><strong>Dòng tối đa:</strong> 8A mỗi tiếp điểm</li>
    <li><strong>Tổng dòng:</strong> không vượt quá 8A cho cùng 1 nhóm COM</li>
</ul>

<div class="note-box note-box--danger">
    <div class="note-title">🔴 CẢNH BÁO AN TOÀN</div>
    <ul>
        <li>Không vượt quá dòng cho phép — có thể cháy relay!</li>
        <li>Tải cảm ứng (motor, cuộn hút) phải gắn <strong>diode bảo vệ</strong> hoặc <strong>RC snubber</strong></li>
        <li>Luôn kiểm tra đấu nối trước khi cấp nguồn</li>
    </ul>
</div>
"""
        },
        {
            "title": "Module mở rộng",
            "type": "theory",
            "content": """
<p>ZEN hỗ trợ kết nối tối đa <strong>3 module mở rộng</strong> qua cổng Expansion Port, tăng I/O lên tới 44 điểm:</p>
<table>
    <thead>
        <tr><th>Module</th><th>Thêm Input</th><th>Thêm Output</th><th>Tổng I/O</th></tr>
    </thead>
    <tbody>
        <tr><td>CPU (10 I/O)</td><td>6</td><td>4</td><td>10</td></tr>
        <tr><td>+ 1 module</td><td>+4</td><td>+4</td><td>18</td></tr>
        <tr><td>+ 2 module</td><td>+4</td><td>+4</td><td>26</td></tr>
        <tr><td>+ 3 module (max)</td><td>+4</td><td>+4</td><td>34</td></tr>
    </tbody>
</table>

<div class="note-box note-box--info">
    <div class="note-title">ℹ️ Quy tắc mở rộng</div>
    <p>Module mở rộng phải cùng dạng nguồn (AC hoặc DC) với CPU. Gắn module từ trái sang phải, cạnh CPU.</p>
</div>
"""
        }
    ]
}
