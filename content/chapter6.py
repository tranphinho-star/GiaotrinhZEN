chapter = {
    "id": 6,
    "title": "Counter (Bộ đếm)",
    "icon": "🔢",
    "description": "Sử dụng bộ đếm trong ZEN: Up Counter, Down Counter, ứng dụng đếm sản phẩm và chu kỳ.",
    "sections": [
        {
            "title": "Các loại Counter",
            "type": "theory",
            "content": """
<p>ZEN hỗ trợ <strong>16 Counter</strong> (C#0 ~ C#f). Có thể đếm lên hoặc đếm xuống:</p>

<table>
    <thead><tr><th>Loại</th><th>Mô tả</th><th>Phạm vi đếm</th></tr></thead>
    <tbody>
        <tr><td><strong>Up Counter</strong></td><td>Đếm lên từ 0. Khi đạt giá trị cài đặt → Output ON</td><td>1 ~ 99,999,999</td></tr>
        <tr><td><strong>Down Counter</strong></td><td>Đếm xuống từ giá trị cài đặt. Khi = 0 → Output ON</td><td>1 ~ 99,999,999</td></tr>
    </tbody>
</table>

<div class="note-box note-box--info">
    <div class="note-title">ℹ️ Đặc điểm Counter ZEN</div>
    <ul>
        <li>Giá trị đếm được <strong>giữ lại khi mất nguồn</strong> (Retentive)</li>
        <li>Cần dùng lệnh <strong>RESET</strong> riêng để đưa Counter về 0</li>
        <li>Model DC hỗ trợ <strong>High-speed Counter</strong> tới 150 Hz</li>
    </ul>
</div>
"""
        },
        {
            "title": "Sơ đồ Ladder — Up Counter",
            "type": "diagram",
            "content": """
<div class="diagram-container">
    <svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg" style="max-width:680px">
        <text x="350" y="22" text-anchor="middle" fill="#f1f5f9" font-size="13" font-weight="600" font-family="Inter">Up Counter — Đếm sản phẩm</text>
        
        <!-- Power Rails -->
        <line x1="50" y1="40" x2="50" y2="200" stroke="#f97316" stroke-width="3"/>
        <line x1="620" y1="40" x2="620" y2="200" stroke="#f97316" stroke-width="3"/>
        
        <!-- Rung 1: I0 (Sensor) → C#0 Counter -->
        <text x="50" y="55" fill="#64748b" font-size="9" font-family="Inter">Rung 1</text>
        <line x1="50" y1="80" x2="150" y2="80" stroke="#94a3b8" stroke-width="2"/>
        <line x1="150" y1="60" x2="150" y2="100" stroke="#3b82f6" stroke-width="2"/>
        <line x1="190" y1="60" x2="190" y2="100" stroke="#3b82f6" stroke-width="2"/>
        <text x="170" y="55" text-anchor="middle" fill="#60a5fa" font-size="11" font-weight="600" font-family="monospace">I0</text>
        <text x="170" y="118" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">(Cảm biến)</text>
        
        <line x1="190" y1="80" x2="350" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Counter Block -->
        <rect x="350" y="55" width="140" height="50" rx="6" fill="rgba(168,85,247,0.08)" stroke="#a855f7" stroke-width="2"/>
        <text x="420" y="75" text-anchor="middle" fill="#a855f7" font-size="11" font-weight="700" font-family="monospace">C#0 UP</text>
        <text x="420" y="95" text-anchor="middle" fill="#c084fc" font-size="10" font-family="monospace">SV = 100</text>
        
        <line x1="490" y1="80" x2="620" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Rung 2: C#0 → Q0 (Output) -->
        <text x="50" y="145" fill="#64748b" font-size="9" font-family="Inter">Rung 2</text>
        <line x1="50" y1="170" x2="150" y2="170" stroke="#94a3b8" stroke-width="2"/>
        <line x1="150" y1="150" x2="150" y2="190" stroke="#a855f7" stroke-width="2"/>
        <line x1="190" y1="150" x2="190" y2="190" stroke="#a855f7" stroke-width="2"/>
        <text x="170" y="145" text-anchor="middle" fill="#c084fc" font-size="11" font-weight="600" font-family="monospace">C#0</text>
        <text x="170" y="208" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">(Counter bit)</text>
        
        <line x1="190" y1="170" x2="420" y2="170" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Coil Q0 -->
        <circle cx="460" cy="170" r="18" fill="none" stroke="#10b981" stroke-width="2"/>
        <text x="460" y="175" text-anchor="middle" fill="#6ee7b7" font-size="11" font-weight="600" font-family="monospace">Q0</text>
        <text x="460" y="208" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">(Đèn báo đủ số)</text>
        
        <line x1="478" y1="170" x2="620" y2="170" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Explanation -->
        <rect x="80" y="230" width="540" height="35" rx="8" fill="rgba(168,85,247,0.06)" stroke="rgba(168,85,247,0.15)" stroke-width="1"/>
        <text x="350" y="252" text-anchor="middle" fill="#c084fc" font-size="11" font-family="Inter">🔢 Mỗi lần I0 (cảm biến) phát hiện sản phẩm → C#0 tăng 1. Khi đạt 100 → Q0 ON</text>
    </svg>
    <div class="diagram-caption">Hình 6.1 — Up Counter đếm 100 sản phẩm</div>
</div>
"""
        },
        {
            "title": "Reset Counter",
            "type": "theory",
            "content": """
<p>Counter trong ZEN giữ giá trị cho đến khi được <strong>Reset</strong>. Để reset counter, dùng tiếp điểm riêng:</p>

<div class="diagram-container">
    <svg viewBox="0 0 600 120" xmlns="http://www.w3.org/2000/svg" style="max-width:580px">
        <text x="300" y="18" text-anchor="middle" fill="#f1f5f9" font-size="12" font-weight="600" font-family="Inter">Reset Counter C#0</text>
        
        <line x1="30" y1="30" x2="30" y2="100" stroke="#f97316" stroke-width="3"/>
        <line x1="550" y1="30" x2="550" y2="100" stroke="#f97316" stroke-width="3"/>
        
        <line x1="30" y1="65" x2="130" y2="65" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- I1 Contact (Reset button) -->
        <line x1="130" y1="45" x2="130" y2="85" stroke="#ef4444" stroke-width="2"/>
        <line x1="170" y1="45" x2="170" y2="85" stroke="#ef4444" stroke-width="2"/>
        <text x="150" y="40" text-anchor="middle" fill="#fca5a5" font-size="11" font-weight="600" font-family="monospace">I1</text>
        <text x="150" y="103" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">(Nút Reset)</text>
        
        <line x1="170" y1="65" x2="350" y2="65" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Reset Counter Block -->
        <rect x="350" y="45" width="100" height="40" rx="6" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="1.5"/>
        <text x="400" y="62" text-anchor="middle" fill="#ef4444" font-size="10" font-weight="700" font-family="monospace">RST C#0</text>
        <text x="400" y="78" text-anchor="middle" fill="#fca5a5" font-size="9" font-family="monospace">Reset</text>
        
        <line x1="450" y1="65" x2="550" y2="65" stroke="#94a3b8" stroke-width="2"/>
    </svg>
    <div class="diagram-caption">Hình 6.2 — Reset Counter bằng nút nhấn I1</div>
</div>
"""
        },
        {
            "title": "Ứng dụng Counter thực tế",
            "type": "theory",
            "content": """
<ul>
    <li>📦 <strong>Đếm sản phẩm trên băng tải:</strong> Cảm biến quang phát hiện sản phẩm → Counter đếm → đủ số → báo hiệu</li>
    <li>🔄 <strong>Đếm chu kỳ hoạt động:</strong> Đếm số lần đóng/mở van → bảo trì định kỳ</li>
    <li>🅿️ <strong>Quản lý bãi đỗ xe:</strong> Đếm xe vào/ra → hiển thị còn chỗ</li>
    <li>🏭 <strong>Đóng gói tự động:</strong> Đếm 12 sản phẩm → kích hoạt đóng thùng</li>
</ul>

<div class="note-box note-box--warning">
    <div class="note-title">⚠️ Lưu ý về tần số đếm</div>
    <p>Counter thường chỉ đếm tối đa <strong>10 Hz</strong> (10 xung/giây). Nếu cần đếm nhanh hơn (ví dụ encoder), 
    dùng <strong>High-speed Counter</strong> trên model DC (tối đa 150 Hz).</p>
</div>
"""
        }
    ]
}
