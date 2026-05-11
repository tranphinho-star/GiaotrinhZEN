chapter = {
    "id": 9,
    "title": "Phần mềm ZEN Support",
    "icon": "💻",
    "description": "Hướng dẫn cài đặt và sử dụng ZEN Support Software để lập trình trên PC, mô phỏng và nạp chương trình.",
    "sections": [
        {
            "title": "Giới thiệu ZEN Support Software",
            "type": "theory",
            "content": """
<p><strong>ZEN Support Software</strong> là phần mềm miễn phí của Omron, cho phép:</p>
<ul>
    <li>📝 <strong>Lập trình Ladder</strong> trên PC bằng giao diện kéo-thả trực quan</li>
    <li>🧪 <strong>Mô phỏng (Simulation)</strong> — test chương trình mà không cần ZEN thật</li>
    <li>📤 <strong>Upload/Download</strong> — nạp chương trình xuống ZEN hoặc đọc về PC</li>
    <li>🔍 <strong>Online Monitor</strong> — giám sát real-time trạng thái I/O</li>
    <li>💾 <strong>Lưu/Mở** project</strong> — quản lý nhiều chương trình</li>
</ul>

<div class="note-box note-box--info">
    <div class="note-title">ℹ️ Yêu cầu hệ thống</div>
    <ul>
        <li>Windows 7 / 8 / 10 / 11</li>
        <li>Cáp kết nối: ZEN-CIF01 (RS-232) hoặc USB adapter</li>
        <li>Tải phần mềm: <strong>automation.omron.com</strong> → Support → Downloads</li>
    </ul>
</div>
"""
        },
        {
            "title": "Giao diện phần mềm",
            "type": "diagram",
            "content": """
<div class="diagram-container">
    <svg viewBox="0 0 750 420" xmlns="http://www.w3.org/2000/svg" style="max-width:730px">
        <text x="375" y="22" text-anchor="middle" fill="#f1f5f9" font-size="14" font-weight="600" font-family="Inter">Giao diện ZEN Support Software</text>
        
        <!-- Window Frame -->
        <rect x="30" y="40" width="690" height="370" rx="8" fill="#1a1a2e" stroke="#334155" stroke-width="2"/>
        
        <!-- Title Bar -->
        <rect x="30" y="40" width="690" height="30" rx="8" fill="#16213e" stroke="none"/>
        <rect x="30" y="60" width="690" height="10" fill="#16213e" stroke="none"/>
        <circle cx="52" cy="55" r="6" fill="#ef4444"/>
        <circle cx="72" cy="55" r="6" fill="#f59e0b"/>
        <circle cx="92" cy="55" r="6" fill="#10b981"/>
        <text x="375" y="59" text-anchor="middle" fill="#94a3b8" font-size="11" font-weight="600" font-family="Inter">ZEN Support Software — [Project1.zpp]</text>
        
        <!-- Menu Bar -->
        <rect x="30" y="70" width="690" height="25" fill="rgba(255,255,255,0.03)"/>
        <text x="55" y="87" fill="#94a3b8" font-size="10" font-family="Inter">File</text>
        <text x="95" y="87" fill="#94a3b8" font-size="10" font-family="Inter">Edit</text>
        <text x="135" y="87" fill="#94a3b8" font-size="10" font-family="Inter">View</text>
        <text x="180" y="87" fill="#94a3b8" font-size="10" font-family="Inter">Program</text>
        <text x="240" y="87" fill="#94a3b8" font-size="10" font-family="Inter">PLC</text>
        <text x="280" y="87" fill="#94a3b8" font-size="10" font-family="Inter">Simulate</text>
        <text x="340" y="87" fill="#94a3b8" font-size="10" font-family="Inter">Help</text>
        
        <!-- Toolbar -->
        <rect x="30" y="95" width="690" height="30" fill="rgba(249,115,22,0.03)"/>
        <rect x="45" y="100" width="22" height="20" rx="3" fill="rgba(59,130,246,0.15)" stroke="#3b82f6" stroke-width="1"/>
        <text x="56" y="114" text-anchor="middle" fill="#60a5fa" font-size="10" font-family="Inter">📄</text>
        <rect x="72" y="100" width="22" height="20" rx="3" fill="rgba(59,130,246,0.15)" stroke="#3b82f6" stroke-width="1"/>
        <text x="83" y="114" text-anchor="middle" fill="#60a5fa" font-size="10" font-family="Inter">💾</text>
        <rect x="100" y="100" width="22" height="20" rx="3" fill="rgba(16,185,129,0.15)" stroke="#10b981" stroke-width="1"/>
        <text x="111" y="114" text-anchor="middle" fill="#10b981" font-size="10" font-family="Inter">▶</text>
        <rect x="128" y="100" width="22" height="20" rx="3" fill="rgba(239,68,68,0.15)" stroke="#ef4444" stroke-width="1"/>
        <text x="139" y="114" text-anchor="middle" fill="#ef4444" font-size="10" font-family="Inter">⬛</text>
        <rect x="156" y="100" width="22" height="20" rx="3" fill="rgba(6,182,212,0.15)" stroke="#06b6d4" stroke-width="1"/>
        <text x="167" y="114" text-anchor="middle" fill="#06b6d4" font-size="10" font-family="Inter">📤</text>
        <rect x="184" y="100" width="22" height="20" rx="3" fill="rgba(6,182,212,0.15)" stroke="#06b6d4" stroke-width="1"/>
        <text x="195" y="114" text-anchor="middle" fill="#06b6d4" font-size="10" font-family="Inter">📥</text>
        
        <text x="220" y="113" fill="#64748b" font-size="8" font-family="Inter">New Save  Run Stop Upload Download</text>
        
        <!-- Ladder Editor Area -->
        <rect x="40" y="130" width="500" height="225" rx="4" fill="#0d1117" stroke="#1e293b" stroke-width="1"/>
        <text x="290" y="150" text-anchor="middle" fill="#475569" font-size="10" font-family="Inter">LADDER DIAGRAM EDITOR</text>
        
        <!-- Power Rails -->
        <line x1="60" y1="165" x2="60" y2="340" stroke="#f97316" stroke-width="2"/>
        <line x1="520" y1="165" x2="520" y2="340" stroke="#f97316" stroke-width="2"/>
        
        <!-- Rung 1 -->
        <text x="50" y="185" fill="#475569" font-size="8" font-family="monospace">01</text>
        <line x1="60" y1="195" x2="140" y2="195" stroke="#64748b" stroke-width="1.5"/>
        <line x1="140" y1="180" x2="140" y2="210" stroke="#3b82f6" stroke-width="2"/>
        <line x1="170" y1="180" x2="170" y2="210" stroke="#3b82f6" stroke-width="2"/>
        <text x="155" y="177" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I0</text>
        <line x1="170" y1="195" x2="420" y2="195" stroke="#64748b" stroke-width="1.5"/>
        <circle cx="460" cy="195" r="14" fill="none" stroke="#10b981" stroke-width="1.5"/>
        <text x="460" y="199" text-anchor="middle" fill="#6ee7b7" font-size="9" font-weight="600" font-family="monospace">Q0</text>
        <line x1="474" y1="195" x2="520" y2="195" stroke="#64748b" stroke-width="1.5"/>
        
        <!-- Rung 2 -->
        <text x="50" y="245" fill="#475569" font-size="8" font-family="monospace">02</text>
        <line x1="60" y1="255" x2="140" y2="255" stroke="#64748b" stroke-width="1.5"/>
        <line x1="140" y1="240" x2="140" y2="270" stroke="#3b82f6" stroke-width="2"/>
        <line x1="170" y1="240" x2="170" y2="270" stroke="#3b82f6" stroke-width="2"/>
        <text x="155" y="237" text-anchor="middle" fill="#60a5fa" font-size="10" font-weight="600" font-family="monospace">I1</text>
        <line x1="170" y1="255" x2="270" y2="255" stroke="#64748b" stroke-width="1.5"/>
        <rect x="270" y="240" width="80" height="30" rx="4" fill="rgba(6,182,212,0.08)" stroke="#06b6d4" stroke-width="1"/>
        <text x="310" y="258" text-anchor="middle" fill="#06b6d4" font-size="9" font-weight="600" font-family="monospace">T#0 TON</text>
        <line x1="350" y1="255" x2="520" y2="255" stroke="#64748b" stroke-width="1.5"/>
        
        <!-- Rung 3 -->
        <text x="50" y="305" fill="#475569" font-size="8" font-family="monospace">03</text>
        <line x1="60" y1="315" x2="140" y2="315" stroke="#64748b" stroke-width="1.5"/>
        <line x1="140" y1="300" x2="140" y2="330" stroke="#06b6d4" stroke-width="2"/>
        <line x1="170" y1="300" x2="170" y2="330" stroke="#06b6d4" stroke-width="2"/>
        <text x="155" y="297" text-anchor="middle" fill="#67d6e8" font-size="10" font-weight="600" font-family="monospace">T#0</text>
        <line x1="170" y1="315" x2="420" y2="315" stroke="#64748b" stroke-width="1.5"/>
        <circle cx="460" cy="315" r="14" fill="none" stroke="#10b981" stroke-width="1.5"/>
        <text x="460" y="319" text-anchor="middle" fill="#6ee7b7" font-size="9" font-weight="600" font-family="monospace">Q1</text>
        <line x1="474" y1="315" x2="520" y2="315" stroke="#64748b" stroke-width="1.5"/>
        
        <!-- Properties Panel (Right) -->
        <rect x="550" y="130" width="160" height="225" rx="4" fill="rgba(255,255,255,0.02)" stroke="#1e293b" stroke-width="1"/>
        <text x="630" y="150" text-anchor="middle" fill="#94a3b8" font-size="10" font-weight="600" font-family="Inter">PROPERTIES</text>
        <line x1="560" y1="157" x2="700" y2="157" stroke="#1e293b" stroke-width="1"/>
        
        <text x="565" y="178" fill="#64748b" font-size="9" font-family="Inter">Timer: T#0</text>
        <text x="565" y="198" fill="#64748b" font-size="9" font-family="Inter">Type: On-Delay</text>
        <text x="565" y="218" fill="#64748b" font-size="9" font-family="Inter">Time: 5.0 sec</text>
        <text x="565" y="248" fill="#64748b" font-size="9" font-family="Inter">Counter: C#0</text>
        <text x="565" y="268" fill="#64748b" font-size="9" font-family="Inter">Type: Up</text>
        <text x="565" y="288" fill="#64748b" font-size="9" font-family="Inter">SV: 100</text>
        
        <!-- Status Bar -->
        <rect x="30" y="370" width="690" height="30" rx="0" fill="rgba(255,255,255,0.02)"/>
        <rect x="30" y="390" width="690" height="20" rx="8" fill="none"/>
        <text x="55" y="390" fill="#10b981" font-size="9" font-family="Inter">● Connected</text>
        <text x="200" y="390" fill="#64748b" font-size="9" font-family="Inter">ZEN-10C1AR-A-V2</text>
        <text x="400" y="390" fill="#64748b" font-size="9" font-family="Inter">COM3: 9600 bps</text>
        <text x="600" y="390" fill="#64748b" font-size="9" font-family="Inter">Lines: 3/96</text>
    </svg>
    <div class="diagram-caption">Hình 9.1 — Giao diện ZEN Support Software</div>
</div>
"""
        },
        {
            "title": "Quy trình lập trình trên PC",
            "type": "theory",
            "content": """
<div class="step-card">
    <div class="step-card__num">1</div>
    <div class="step-card__content">
        <div class="step-card__title">Tạo Project mới</div>
        <div class="step-card__desc">File → New → chọn model ZEN (ví dụ 10C1AR-A-V2) → OK.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">2</div>
    <div class="step-card__content">
        <div class="step-card__title">Viết chương trình Ladder</div>
        <div class="step-card__desc">Click vào ô trống → chọn loại tiếp điểm/cuộn dây → gán địa chỉ I/O → hoàn thành từng rung.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">3</div>
    <div class="step-card__content">
        <div class="step-card__title">Mô phỏng (Simulate)</div>
        <div class="step-card__desc">Simulate → Start → click vào Input để bật/tắt thủ công → quan sát Output hoạt động.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">4</div>
    <div class="step-card__content">
        <div class="step-card__title">Kết nối ZEN</div>
        <div class="step-card__desc">Nối cáp ZEN-CIF01, chọn COM port → PLC → Connect. Đảm bảo ZEN ở chế độ STOP.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">5</div>
    <div class="step-card__content">
        <div class="step-card__title">Download chương trình</div>
        <div class="step-card__desc">PLC → Download → xác nhận → chương trình được nạp xuống ZEN.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">6</div>
    <div class="step-card__content">
        <div class="step-card__title">Chạy và giám sát</div>
        <div class="step-card__desc">Chuyển ZEN sang RUN → PLC → Monitor → xem trạng thái real-time trên PC.</div>
    </div>
</div>
"""
        },
        {
            "title": "Upload & Download",
            "type": "theory",
            "content": """
<table>
    <thead><tr><th>Thao tác</th><th>Hướng</th><th>Mô tả</th></tr></thead>
    <tbody>
        <tr>
            <td><strong>Download</strong></td>
            <td>PC → ZEN</td>
            <td>Nạp chương trình từ máy tính xuống ZEN. ZEN phải ở <strong>STOP</strong>.</td>
        </tr>
        <tr>
            <td><strong>Upload</strong></td>
            <td>ZEN → PC</td>
            <td>Đọc chương trình từ ZEN về máy tính để xem/sửa/backup.</td>
        </tr>
    </tbody>
</table>

<div class="note-box note-box--warning">
    <div class="note-title">⚠️ Lưu ý quan trọng</div>
    <ul>
        <li><strong>Download sẽ ghi đè</strong> chương trình cũ trong ZEN — hãy Upload backup trước!</li>
        <li>ZEN phải ở chế độ <strong>STOP</strong> khi Download</li>
        <li>Nếu ZEN có mật khẩu bảo vệ, phải nhập đúng mật khẩu mới Upload/Download được</li>
    </ul>
</div>
"""
        }
    ]
}
