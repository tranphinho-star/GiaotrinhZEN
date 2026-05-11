chapter = {
    "id": 4,
    "title": "Lập trình Ladder cơ bản",
    "icon": "📐",
    "description": "Hiểu nguyên lý lập trình Ladder Logic: tiếp điểm NO/NC, cuộn dây, cổng logic AND/OR/NOT.",
    "sections": [
        {
            "title": "Ladder Logic là gì?",
            "type": "theory",
            "content": """
<p><strong>Ladder Logic</strong> (biểu đồ thang) là ngôn ngữ lập trình dạng đồ họa, mô phỏng mạch relay điện. 
Chương trình được bố trí giữa 2 thanh dọc (power rail), mỗi hàng ngang gọi là 1 <em>rung</em> (nấc thang).</p>

<ul>
    <li><strong>Thanh dọc trái</strong> = nguồn L (+)</li>
    <li><strong>Thanh dọc phải</strong> = nguồn N (-)</li>
    <li><strong>Rung (hàng ngang)</strong> = 1 dòng logic: Input → Output</li>
</ul>

<div class="note-box note-box--info">
    <div class="note-title">ℹ️ Quy ước đọc Ladder</div>
    <p>Đọc từ <strong>trái sang phải, trên xuống dưới</strong>. Tín hiệu "chạy" từ thanh L, qua các tiếp điểm, đến cuộn dây ở thanh N.</p>
</div>
"""
        },
        {
            "title": "Tiếp điểm NO (Normally Open)",
            "type": "diagram",
            "content": """
<p>Tiếp điểm <strong>NO (Normally Open)</strong> — bình thường <em>hở</em>. Khi Input ON → tiếp điểm đóng → cho dòng qua.</p>

<div class="diagram-container">
    <svg viewBox="0 0 600 150" xmlns="http://www.w3.org/2000/svg" style="max-width:580px">
        <!-- Power Rails -->
        <line x1="50" y1="30" x2="50" y2="120" stroke="#f97316" stroke-width="3" class="ladder-rail"/>
        <line x1="550" y1="30" x2="550" y2="120" stroke="#f97316" stroke-width="3" class="ladder-rail"/>
        <text x="50" y="22" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="monospace">L</text>
        <text x="550" y="22" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="monospace">N</text>
        
        <!-- Rung 1 -->
        <line x1="50" y1="75" x2="180" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- NO Contact -->
        <line x1="180" y1="55" x2="180" y2="95" stroke="#3b82f6" stroke-width="2"/>
        <line x1="220" y1="55" x2="220" y2="95" stroke="#3b82f6" stroke-width="2"/>
        <text x="200" y="50" text-anchor="middle" fill="#60a5fa" font-size="12" font-weight="600" font-family="monospace">I0</text>
        
        <line x1="220" y1="75" x2="420" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Coil -->
        <circle cx="460" cy="75" r="18" fill="none" stroke="#10b981" stroke-width="2"/>
        <text x="460" y="80" text-anchor="middle" fill="#6ee7b7" font-size="12" font-weight="600" font-family="monospace">Q0</text>
        
        <line x1="478" y1="75" x2="550" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Labels -->
        <text x="200" y="120" text-anchor="middle" fill="#3b82f6" font-size="10" font-family="Inter">Tiếp điểm NO</text>
        <text x="200" y="135" text-anchor="middle" fill="#64748b" font-size="9" font-family="Inter">(Normally Open)</text>
        <text x="460" y="115" text-anchor="middle" fill="#10b981" font-size="10" font-family="Inter">Cuộn dây</text>
        <text x="460" y="130" text-anchor="middle" fill="#64748b" font-size="9" font-family="Inter">(Coil/Output)</text>
    </svg>
    <div class="diagram-caption">Hình 4.1 — Tiếp điểm NO và Cuộn dây trong Ladder</div>
</div>

<p><strong>Ý nghĩa:</strong> Khi nút nhấn I0 được nhấn (ON) → Q0 bật (ON). Thả nút → Q0 tắt.</p>
"""
        },
        {
            "title": "Tiếp điểm NC (Normally Closed)",
            "type": "diagram",
            "content": """
<p>Tiếp điểm <strong>NC (Normally Closed)</strong> — bình thường <em>đóng</em>. Khi Input ON → tiếp điểm mở → cắt dòng.</p>

<div class="diagram-container">
    <svg viewBox="0 0 600 150" xmlns="http://www.w3.org/2000/svg" style="max-width:580px">
        <line x1="50" y1="30" x2="50" y2="120" stroke="#f97316" stroke-width="3"/>
        <line x1="550" y1="30" x2="550" y2="120" stroke="#f97316" stroke-width="3"/>
        <text x="50" y="22" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="monospace">L</text>
        <text x="550" y="22" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="monospace">N</text>
        
        <line x1="50" y1="75" x2="180" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- NC Contact (with slash) -->
        <line x1="180" y1="55" x2="180" y2="95" stroke="#ef4444" stroke-width="2"/>
        <line x1="220" y1="55" x2="220" y2="95" stroke="#ef4444" stroke-width="2"/>
        <line x1="185" y1="90" x2="215" y2="60" stroke="#ef4444" stroke-width="2"/>
        <text x="200" y="50" text-anchor="middle" fill="#fca5a5" font-size="12" font-weight="600" font-family="monospace">I1</text>
        
        <line x1="220" y1="75" x2="420" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <circle cx="460" cy="75" r="18" fill="none" stroke="#10b981" stroke-width="2"/>
        <text x="460" y="80" text-anchor="middle" fill="#6ee7b7" font-size="12" font-weight="600" font-family="monospace">Q1</text>
        
        <line x1="478" y1="75" x2="550" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <text x="200" y="120" text-anchor="middle" fill="#ef4444" font-size="10" font-family="Inter">Tiếp điểm NC</text>
        <text x="200" y="135" text-anchor="middle" fill="#64748b" font-size="9" font-family="Inter">(Normally Closed)</text>
    </svg>
    <div class="diagram-caption">Hình 4.2 — Tiếp điểm NC (có dấu gạch chéo)</div>
</div>

<p><strong>Ý nghĩa:</strong> Q1 bật (ON) khi I1 tắt (OFF). Khi I1 ON → Q1 tắt. Thường dùng cho nút <em>Emergency Stop</em>.</p>
"""
        },
        {
            "title": "Mạch AND (Nối tiếp)",
            "type": "diagram",
            "content": """
<p>Hai tiếp điểm <strong>nối tiếp</strong> = logic <strong>AND</strong>: cả 2 phải ON thì đầu ra mới ON.</p>

<div class="diagram-container">
    <svg viewBox="0 0 650 150" xmlns="http://www.w3.org/2000/svg" style="max-width:630px">
        <line x1="50" y1="30" x2="50" y2="120" stroke="#f97316" stroke-width="3"/>
        <line x1="600" y1="30" x2="600" y2="120" stroke="#f97316" stroke-width="3"/>
        <text x="50" y="22" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="monospace">L</text>
        <text x="600" y="22" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="monospace">N</text>
        
        <line x1="50" y1="75" x2="150" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Contact 1 -->
        <line x1="150" y1="55" x2="150" y2="95" stroke="#3b82f6" stroke-width="2"/>
        <line x1="190" y1="55" x2="190" y2="95" stroke="#3b82f6" stroke-width="2"/>
        <text x="170" y="50" text-anchor="middle" fill="#60a5fa" font-size="12" font-weight="600" font-family="monospace">I0</text>
        
        <line x1="190" y1="75" x2="300" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Contact 2 -->
        <line x1="300" y1="55" x2="300" y2="95" stroke="#3b82f6" stroke-width="2"/>
        <line x1="340" y1="55" x2="340" y2="95" stroke="#3b82f6" stroke-width="2"/>
        <text x="320" y="50" text-anchor="middle" fill="#60a5fa" font-size="12" font-weight="600" font-family="monospace">I1</text>
        
        <line x1="340" y1="75" x2="470" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Coil -->
        <circle cx="510" cy="75" r="18" fill="none" stroke="#10b981" stroke-width="2"/>
        <text x="510" y="80" text-anchor="middle" fill="#6ee7b7" font-size="12" font-weight="600" font-family="monospace">Q0</text>
        
        <line x1="528" y1="75" x2="600" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Logic label -->
        <rect x="210" y="105" width="120" height="26" rx="6" fill="rgba(59,130,246,0.1)" stroke="rgba(59,130,246,0.2)" stroke-width="1"/>
        <text x="270" y="123" text-anchor="middle" fill="#60a5fa" font-size="11" font-weight="600" font-family="Inter">AND (I0 ∧ I1)</text>
    </svg>
    <div class="diagram-caption">Hình 4.3 — Mạch AND: Q0 = I0 AND I1</div>
</div>

<p><strong>Bảng chân trị AND:</strong></p>
<table>
    <thead><tr><th>I0</th><th>I1</th><th>Q0</th></tr></thead>
    <tbody>
        <tr><td>OFF</td><td>OFF</td><td>OFF</td></tr>
        <tr><td>ON</td><td>OFF</td><td>OFF</td></tr>
        <tr><td>OFF</td><td>ON</td><td>OFF</td></tr>
        <tr><td>ON</td><td>ON</td><td><strong>ON</strong></td></tr>
    </tbody>
</table>
"""
        },
        {
            "title": "Mạch OR (Song song)",
            "type": "diagram",
            "content": """
<p>Hai tiếp điểm <strong>song song</strong> = logic <strong>OR</strong>: chỉ cần 1 trong 2 ON thì đầu ra ON.</p>

<div class="diagram-container">
    <svg viewBox="0 0 650 200" xmlns="http://www.w3.org/2000/svg" style="max-width:630px">
        <line x1="50" y1="30" x2="50" y2="170" stroke="#f97316" stroke-width="3"/>
        <line x1="600" y1="30" x2="600" y2="170" stroke="#f97316" stroke-width="3"/>
        <text x="50" y="22" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="monospace">L</text>
        <text x="600" y="22" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="monospace">N</text>
        
        <!-- Branch point -->
        <line x1="50" y1="80" x2="150" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Upper branch - I0 -->
        <line x1="150" y1="80" x2="150" y2="65" stroke="#94a3b8" stroke-width="2"/>
        <line x1="150" y1="65" x2="200" y2="65" stroke="#94a3b8" stroke-width="2"/>
        <line x1="200" y1="45" x2="200" y2="85" stroke="#3b82f6" stroke-width="2"/>
        <line x1="240" y1="45" x2="240" y2="85" stroke="#3b82f6" stroke-width="2"/>
        <text x="220" y="40" text-anchor="middle" fill="#60a5fa" font-size="12" font-weight="600" font-family="monospace">I0</text>
        <line x1="240" y1="65" x2="350" y2="65" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Lower branch - I1 -->
        <line x1="150" y1="80" x2="150" y2="130" stroke="#94a3b8" stroke-width="2"/>
        <line x1="150" y1="130" x2="200" y2="130" stroke="#94a3b8" stroke-width="2"/>
        <line x1="200" y1="110" x2="200" y2="150" stroke="#3b82f6" stroke-width="2"/>
        <line x1="240" y1="110" x2="240" y2="150" stroke="#3b82f6" stroke-width="2"/>
        <text x="220" y="105" text-anchor="middle" fill="#60a5fa" font-size="12" font-weight="600" font-family="monospace">I1</text>
        <line x1="240" y1="130" x2="350" y2="130" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Merge point -->
        <line x1="350" y1="65" x2="350" y2="130" stroke="#94a3b8" stroke-width="2"/>
        <line x1="350" y1="80" x2="470" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Coil -->
        <circle cx="510" cy="80" r="18" fill="none" stroke="#10b981" stroke-width="2"/>
        <text x="510" y="85" text-anchor="middle" fill="#6ee7b7" font-size="12" font-weight="600" font-family="monospace">Q0</text>
        <line x1="528" y1="80" x2="600" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Logic label -->
        <rect x="380" y="105" width="115" height="26" rx="6" fill="rgba(16,185,129,0.1)" stroke="rgba(16,185,129,0.2)" stroke-width="1"/>
        <text x="437" y="123" text-anchor="middle" fill="#6ee7b7" font-size="11" font-weight="600" font-family="Inter">OR (I0 ∨ I1)</text>
    </svg>
    <div class="diagram-caption">Hình 4.4 — Mạch OR: Q0 = I0 OR I1</div>
</div>
"""
        },
        {
            "title": "Bảng tóm tắt ký hiệu Ladder",
            "type": "theory",
            "content": """
<table>
    <thead><tr><th>Ký hiệu</th><th>Tên</th><th>Mô tả</th></tr></thead>
    <tbody>
        <tr><td><code>─┤ ├─</code></td><td>NO Contact</td><td>Tiếp điểm thường mở, đóng khi Input ON</td></tr>
        <tr><td><code>─┤/├─</code></td><td>NC Contact</td><td>Tiếp điểm thường đóng, mở khi Input ON</td></tr>
        <tr><td><code>─( )─</code></td><td>Coil (Output)</td><td>Cuộn dây đầu ra, bật khi có dòng qua</td></tr>
        <tr><td><code>─(S)─</code></td><td>SET Coil</td><td>Bật và tự giữ (latch)</td></tr>
        <tr><td><code>─(R)─</code></td><td>RESET Coil</td><td>Tắt (unlatch)</td></tr>
        <tr><td><code>─[TMR]─</code></td><td>Timer</td><td>Bộ định thì</td></tr>
        <tr><td><code>─[CNT]─</code></td><td>Counter</td><td>Bộ đếm</td></tr>
    </tbody>
</table>
"""
        }
    ]
}
