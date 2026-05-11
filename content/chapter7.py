chapter = {
    "id": 7,
    "title": "Lệnh SET/RESET & Mạch tự giữ",
    "icon": "🔒",
    "description": "Sử dụng lệnh SET/RESET để tạo mạch tự giữ (latch), ứng dụng điều khiển ON/OFF bằng 2 nút nhấn.",
    "sections": [
        {
            "title": "Mạch tự giữ (Latch) là gì?",
            "type": "theory",
            "content": """
<p>Trong thực tế, nhiều ứng dụng yêu cầu: <strong>nhấn nút START → thiết bị chạy liên tục, nhấn nút STOP → thiết bị dừng</strong>. 
Đây chính là mạch <em>tự giữ</em> (latch / self-holding).</p>

<p>ZEN hỗ trợ 2 cách tạo mạch tự giữ:</p>
<ul>
    <li><strong>Cách 1:</strong> Dùng tiếp điểm tự giữ (self-holding contact)</li>
    <li><strong>Cách 2:</strong> Dùng lệnh SET / RESET</li>
</ul>
"""
        },
        {
            "title": "Cách 1: Mạch tự giữ bằng tiếp điểm",
            "type": "diagram",
            "content": """
<div class="diagram-container">
    <svg viewBox="0 0 700 220" xmlns="http://www.w3.org/2000/svg" style="max-width:680px">
        <text x="350" y="22" text-anchor="middle" fill="#f1f5f9" font-size="13" font-weight="600" font-family="Inter">Mạch tự giữ (Self-Holding Circuit)</text>
        
        <line x1="40" y1="40" x2="40" y2="190" stroke="#f97316" stroke-width="3"/>
        <line x1="620" y1="40" x2="620" y2="190" stroke="#f97316" stroke-width="3"/>
        
        <!-- Main line -->
        <line x1="40" y1="80" x2="120" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- I0 - START (NO) - upper branch -->
        <line x1="120" y1="80" x2="120" y2="65" stroke="#94a3b8" stroke-width="2"/>
        <line x1="120" y1="65" x2="160" y2="65" stroke="#94a3b8" stroke-width="2"/>
        <line x1="160" y1="45" x2="160" y2="85" stroke="#3b82f6" stroke-width="2"/>
        <line x1="200" y1="45" x2="200" y2="85" stroke="#3b82f6" stroke-width="2"/>
        <text x="180" y="40" text-anchor="middle" fill="#60a5fa" font-size="11" font-weight="600" font-family="monospace">I0</text>
        <text x="180" y="100" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">(START)</text>
        <line x1="200" y1="65" x2="280" y2="65" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Q0 self-hold - lower branch -->
        <line x1="120" y1="80" x2="120" y2="140" stroke="#94a3b8" stroke-width="2"/>
        <line x1="120" y1="140" x2="160" y2="140" stroke="#94a3b8" stroke-width="2"/>
        <line x1="160" y1="120" x2="160" y2="160" stroke="#10b981" stroke-width="2"/>
        <line x1="200" y1="120" x2="200" y2="160" stroke="#10b981" stroke-width="2"/>
        <text x="180" y="115" text-anchor="middle" fill="#6ee7b7" font-size="11" font-weight="600" font-family="monospace">Q0</text>
        <text x="180" y="175" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">(Tự giữ)</text>
        <line x1="200" y1="140" x2="280" y2="140" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Merge -->
        <line x1="280" y1="65" x2="280" y2="140" stroke="#94a3b8" stroke-width="2"/>
        <line x1="280" y1="80" x2="350" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- I1 - STOP (NC) -->
        <line x1="350" y1="60" x2="350" y2="100" stroke="#ef4444" stroke-width="2"/>
        <line x1="390" y1="60" x2="390" y2="100" stroke="#ef4444" stroke-width="2"/>
        <line x1="355" y1="95" x2="385" y2="65" stroke="#ef4444" stroke-width="2"/>
        <text x="370" y="55" text-anchor="middle" fill="#fca5a5" font-size="11" font-weight="600" font-family="monospace">I1</text>
        <text x="370" y="115" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">(STOP - NC)</text>
        
        <line x1="390" y1="80" x2="490" y2="80" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- Coil Q0 -->
        <circle cx="530" cy="80" r="18" fill="none" stroke="#10b981" stroke-width="2"/>
        <text x="530" y="85" text-anchor="middle" fill="#6ee7b7" font-size="11" font-weight="600" font-family="monospace">Q0</text>
        <text x="530" y="115" text-anchor="middle" fill="#64748b" font-size="8" font-family="Inter">(Motor)</text>
        
        <line x1="548" y1="80" x2="620" y2="80" stroke="#94a3b8" stroke-width="2"/>
    </svg>
    <div class="diagram-caption">Hình 7.1 — Mạch tự giữ: I0=START, I1=STOP, Q0=Motor</div>
</div>

<div class="note-box note-box--tip">
    <div class="note-title">💡 Nguyên lý hoạt động</div>
    <ol>
        <li>Nhấn <strong>I0 (START)</strong> → Q0 ON → Motor chạy</li>
        <li>Thả I0 → tiếp điểm Q0 (nhánh dưới) <strong>tự giữ</strong> dòng → Motor vẫn chạy</li>
        <li>Nhấn <strong>I1 (STOP)</strong> → tiếp điểm NC mở → cắt dòng → Q0 OFF → Motor dừng</li>
    </ol>
</div>
"""
        },
        {
            "title": "Cách 2: Dùng lệnh SET / RESET",
            "type": "diagram",
            "content": """
<p>Cách đơn giản hơn — dùng <strong>SET Coil</strong> và <strong>RESET Coil</strong>:</p>

<div class="diagram-container">
    <svg viewBox="0 0 600 200" xmlns="http://www.w3.org/2000/svg" style="max-width:580px">
        <text x="300" y="20" text-anchor="middle" fill="#f1f5f9" font-size="13" font-weight="600" font-family="Inter">Lệnh SET / RESET</text>
        
        <line x1="40" y1="35" x2="40" y2="180" stroke="#f97316" stroke-width="3"/>
        <line x1="530" y1="35" x2="530" y2="180" stroke="#f97316" stroke-width="3"/>
        
        <!-- Rung 1: I0 → SET Q0 -->
        <text x="40" y="50" fill="#64748b" font-size="9" font-family="Inter">Rung 1</text>
        <line x1="40" y1="75" x2="140" y2="75" stroke="#94a3b8" stroke-width="2"/>
        <line x1="140" y1="55" x2="140" y2="95" stroke="#3b82f6" stroke-width="2"/>
        <line x1="180" y1="55" x2="180" y2="95" stroke="#3b82f6" stroke-width="2"/>
        <text x="160" y="50" text-anchor="middle" fill="#60a5fa" font-size="11" font-weight="600" font-family="monospace">I0</text>
        <line x1="180" y1="75" x2="350" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- SET Coil -->
        <circle cx="400" cy="75" r="18" fill="none" stroke="#10b981" stroke-width="2"/>
        <text x="400" y="72" text-anchor="middle" fill="#10b981" font-size="9" font-weight="700" font-family="monospace">S</text>
        <text x="400" y="84" text-anchor="middle" fill="#6ee7b7" font-size="9" font-weight="600" font-family="monospace">Q0</text>
        <line x1="418" y1="75" x2="530" y2="75" stroke="#94a3b8" stroke-width="2"/>
        
        <text x="460" y="60" fill="#10b981" font-size="9" font-family="Inter">← SET (Bật + giữ)</text>
        
        <!-- Rung 2: I1 → RESET Q0 -->
        <text x="40" y="120" fill="#64748b" font-size="9" font-family="Inter">Rung 2</text>
        <line x1="40" y1="150" x2="140" y2="150" stroke="#94a3b8" stroke-width="2"/>
        <line x1="140" y1="130" x2="140" y2="170" stroke="#3b82f6" stroke-width="2"/>
        <line x1="180" y1="130" x2="180" y2="170" stroke="#3b82f6" stroke-width="2"/>
        <text x="160" y="125" text-anchor="middle" fill="#60a5fa" font-size="11" font-weight="600" font-family="monospace">I1</text>
        <line x1="180" y1="150" x2="350" y2="150" stroke="#94a3b8" stroke-width="2"/>
        
        <!-- RESET Coil -->
        <circle cx="400" cy="150" r="18" fill="none" stroke="#ef4444" stroke-width="2"/>
        <text x="400" y="147" text-anchor="middle" fill="#ef4444" font-size="9" font-weight="700" font-family="monospace">R</text>
        <text x="400" y="159" text-anchor="middle" fill="#fca5a5" font-size="9" font-weight="600" font-family="monospace">Q0</text>
        <line x1="418" y1="150" x2="530" y2="150" stroke="#94a3b8" stroke-width="2"/>
        
        <text x="460" y="140" fill="#ef4444" font-size="9" font-family="Inter">← RESET (Tắt)</text>
    </svg>
    <div class="diagram-caption">Hình 7.2 — SET/RESET: I0 bật Q0, I1 tắt Q0</div>
</div>

<div class="note-box note-box--info">
    <div class="note-title">ℹ️ So sánh 2 phương pháp</div>
    <table>
        <thead><tr><th>Tiêu chí</th><th>Tự giữ</th><th>SET/RESET</th></tr></thead>
        <tbody>
            <tr><td>Độ phức tạp</td><td>Phức tạp hơn</td><td>Đơn giản hơn</td></tr>
            <tr><td>Số rung cần</td><td>1 rung (nhưng nhiều nhánh)</td><td>2 rung riêng biệt</td></tr>
            <tr><td>Ưu tiên</td><td>STOP ưu tiên (NC nối tiếp)</td><td>Lệnh sau ưu tiên</td></tr>
            <tr><td>Ứng dụng</td><td>Mạch START/STOP chuẩn</td><td>Điều khiển đơn giản</td></tr>
        </tbody>
    </table>
</div>
"""
        },
        {
            "title": "Ví dụ: Điều khiển Motor 2 nút nhấn",
            "type": "exercise",
            "content": """
<div class="exercise-card">
    <div class="exercise-card__header">
        <span class="exercise-card__num">BT</span>
        <span class="exercise-card__title">Bài tập: Điều khiển Motor bằng 2 nút START/STOP</span>
        <span class="exercise-card__toggle">▼</span>
    </div>
    <div class="exercise-card__body">
        <div class="exercise-card__content">
            <p><strong>Yêu cầu:</strong></p>
            <ul>
                <li>I0 = Nút START (NO — thường mở)</li>
                <li>I1 = Nút STOP (NC — thường đóng — nút dừng khẩn cấp)</li>
                <li>Q0 = Motor chính</li>
                <li>Q1 = Đèn báo motor đang chạy</li>
            </ul>
            <p><strong>Hoạt động mong muốn:</strong></p>
            <ol>
                <li>Nhấn START → Motor chạy, đèn sáng</li>
                <li>Thả START → Motor vẫn chạy (tự giữ)</li>
                <li>Nhấn STOP → Motor dừng, đèn tắt</li>
            </ol>
            <div class="note-box note-box--tip">
                <div class="note-title">💡 Gợi ý</div>
                <p>Dùng mạch tự giữ cho Q0, sau đó dùng tiếp điểm Q0 để điều khiển Q1 (đèn báo).</p>
            </div>
        </div>
    </div>
</div>
"""
        }
    ]
}
