chapter = {
    "id": 3,
    "title": "Giao diện LCD & Phím bấm",
    "icon": "📟",
    "description": "Hướng dẫn sử dụng màn hình LCD, các phím điều khiển và menu hệ thống trên ZEN.",
    "sections": [
        {
            "title": "Màn hình LCD",
            "type": "theory",
            "content": """
<p>ZEN tích hợp màn hình LCD hiển thị <strong>4 dòng</strong>, cung cấp thông tin:</p>
<ul>
    <li><strong>Dòng 1:</strong> Trạng thái RUN/STOP và thời gian</li>
    <li><strong>Dòng 2-3:</strong> Trạng thái Input/Output (I0~I5, Q0~Q3)</li>
    <li><strong>Dòng 4:</strong> Menu hoặc thông tin bổ sung</li>
</ul>

<div class="diagram-container">
    <svg viewBox="0 0 500 250" xmlns="http://www.w3.org/2000/svg" style="max-width:480px">
        <!-- LCD Frame -->
        <rect x="100" y="20" width="300" height="160" rx="12" fill="#0a1628" stroke="#3b82f6" stroke-width="2"/>
        <rect x="115" y="35" width="270" height="130" rx="6" fill="#0d2847" stroke="#1e40af" stroke-width="1"/>
        
        <!-- LCD Content -->
        <text x="130" y="62" fill="#22d3ee" font-size="14" font-weight="600" font-family="monospace">RUN  14:30  MON</text>
        <text x="130" y="88" fill="#22d3ee" font-size="14" font-family="monospace">I: ● ● ○ ○ ○ ○</text>
        <text x="130" y="114" fill="#22d3ee" font-size="14" font-family="monospace">Q: ● ○ ● ○</text>
        <text x="130" y="140" fill="#22d3ee" font-size="13" font-family="monospace">T#0001  C#0000</text>
        
        <!-- Status indicator -->
        <circle cx="362" y="55" r="5" fill="#10b981">
            <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
        </circle>
        
        <!-- Labels -->
        <text x="420" y="58" fill="#64748b" font-size="9" font-family="Inter">← Trạng thái</text>
        <text x="420" y="85" fill="#64748b" font-size="9" font-family="Inter">← Inputs (●=ON)</text>
        <text x="420" y="112" fill="#64748b" font-size="9" font-family="Inter">← Outputs</text>
        <text x="420" y="138" fill="#64748b" font-size="9" font-family="Inter">← Timer/Counter</text>
        
        <!-- Buttons below LCD -->
        <rect x="150" y="200" width="50" height="30" rx="6" fill="rgba(249,115,22,0.15)" stroke="#f97316" stroke-width="1.5" class="hoverable"/>
        <text x="175" y="220" text-anchor="middle" fill="#f97316" font-size="11" font-weight="600" font-family="Inter">OK</text>
        
        <rect x="210" y="200" width="50" height="30" rx="6" fill="rgba(100,116,139,0.15)" stroke="#64748b" stroke-width="1.5" class="hoverable"/>
        <text x="235" y="220" text-anchor="middle" fill="#94a3b8" font-size="11" font-weight="600" font-family="Inter">ESC</text>
        
        <rect x="270" y="200" width="50" height="30" rx="6" fill="rgba(59,130,246,0.15)" stroke="#3b82f6" stroke-width="1.5" class="hoverable"/>
        <text x="295" y="220" text-anchor="middle" fill="#60a5fa" font-size="14" font-weight="600" font-family="Inter">▲</text>
        
        <rect x="330" y="200" width="50" height="30" rx="6" fill="rgba(59,130,246,0.15)" stroke="#3b82f6" stroke-width="1.5" class="hoverable"/>
        <text x="355" y="220" text-anchor="middle" fill="#60a5fa" font-size="14" font-weight="600" font-family="Inter">▼</text>
    </svg>
    <div class="diagram-caption">Hình 3.1 — Giao diện LCD và các nút bấm trên ZEN</div>
</div>
"""
        },
        {
            "title": "Chức năng các phím bấm",
            "type": "theory",
            "content": """
<table>
    <thead>
        <tr><th>Phím</th><th>Chế độ bình thường</th><th>Chế độ lập trình</th></tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>OK</strong></td>
            <td>Vào menu chính</td>
            <td>Xác nhận lựa chọn / Chèn lệnh</td>
        </tr>
        <tr>
            <td><strong>ESC</strong></td>
            <td>Quay lại màn hình chính</td>
            <td>Hủy / Quay lại bước trước</td>
        </tr>
        <tr>
            <td><strong>▲</strong></td>
            <td>Di chuyển lên / Tăng giá trị</td>
            <td>Di chuyển lên trong danh sách lệnh</td>
        </tr>
        <tr>
            <td><strong>▼</strong></td>
            <td>Di chuyển xuống / Giảm giá trị</td>
            <td>Di chuyển xuống trong danh sách lệnh</td>
        </tr>
        <tr>
            <td><strong>OK + ▲</strong></td>
            <td colspan="2">Chuyển giữa RUN ↔ STOP</td>
        </tr>
        <tr>
            <td><strong>OK + ▼</strong></td>
            <td colspan="2">Vào chế độ lập trình (Program Mode)</td>
        </tr>
    </tbody>
</table>

<div class="note-box note-box--tip">
    <div class="note-title">💡 Phím tắt quan trọng</div>
    <ul>
        <li>Nhấn giữ <strong>OK + ▲</strong> (3 giây) → Chuyển RUN ↔ STOP</li>
        <li>Nhấn giữ <strong>OK + ▼</strong> (3 giây) → Vào Menu lập trình</li>
        <li>Nhấn <strong>ESC</strong> 2 lần liên tiếp → Quay về màn hình chính</li>
    </ul>
</div>
"""
        },
        {
            "title": "Cấu trúc Menu hệ thống",
            "type": "diagram",
            "content": """
<div class="diagram-container">
    <svg viewBox="0 0 700 380" xmlns="http://www.w3.org/2000/svg" style="max-width:680px">
        <text x="350" y="25" text-anchor="middle" fill="#f1f5f9" font-size="14" font-weight="600" font-family="Inter">Cấu trúc Menu ZEN</text>
        
        <!-- Main Menu -->
        <rect x="260" y="45" width="180" height="36" rx="8" fill="rgba(249,115,22,0.12)" stroke="#f97316" stroke-width="2"/>
        <text x="350" y="68" text-anchor="middle" fill="#f97316" font-size="12" font-weight="700" font-family="Inter">MAIN MENU</text>
        
        <!-- Branches -->
        <!-- PARAMETER -->
        <line x1="200" y1="81" x2="200" y2="120" stroke="#64748b" stroke-width="1.5"/>
        <line x1="200" y1="81" x2="260" y2="81" stroke="#64748b" stroke-width="1.5"/>
        <rect x="100" y="120" width="200" height="32" rx="6" fill="rgba(59,130,246,0.08)" stroke="#3b82f6" stroke-width="1"/>
        <text x="200" y="141" text-anchor="middle" fill="#60a5fa" font-size="11" font-weight="600" font-family="Inter">1. PARAMETER — Cài đặt</text>
        
        <!-- Sub items -->
        <line x1="140" y1="152" x2="140" y2="172" stroke="#475569" stroke-width="1"/>
        <rect x="70" y="172" width="140" height="24" rx="4" fill="rgba(255,255,255,0.02)" stroke="#334155" stroke-width="1"/>
        <text x="140" y="188" text-anchor="middle" fill="#94a3b8" font-size="9" font-family="Inter">Clock / Timer Setting</text>
        
        <line x1="260" y1="152" x2="260" y2="172" stroke="#475569" stroke-width="1"/>
        <rect x="190" y="172" width="140" height="24" rx="4" fill="rgba(255,255,255,0.02)" stroke="#334155" stroke-width="1"/>
        <text x="260" y="188" text-anchor="middle" fill="#94a3b8" font-size="9" font-family="Inter">Display / Password</text>

        <!-- PROGRAM -->
        <line x1="350" y1="81" x2="350" y2="120" stroke="#64748b" stroke-width="1.5"/>
        <rect x="250" y="120" width="200" height="32" rx="6" fill="rgba(16,185,129,0.08)" stroke="#10b981" stroke-width="1"/>
        <text x="350" y="141" text-anchor="middle" fill="#6ee7b7" font-size="11" font-weight="600" font-family="Inter">2. PROGRAM — Lập trình</text>
        
        <line x1="310" y1="152" x2="310" y2="172" stroke="#475569" stroke-width="1"/>
        <rect x="240" y="172" width="140" height="24" rx="4" fill="rgba(255,255,255,0.02)" stroke="#334155" stroke-width="1"/>
        <text x="310" y="188" text-anchor="middle" fill="#94a3b8" font-size="9" font-family="Inter">Edit / View / Delete</text>
        
        <line x1="410" y1="152" x2="410" y2="172" stroke="#475569" stroke-width="1"/>
        <rect x="340" y="172" width="140" height="24" rx="4" fill="rgba(255,255,255,0.02)" stroke="#334155" stroke-width="1"/>
        <text x="410" y="188" text-anchor="middle" fill="#94a3b8" font-size="9" font-family="Inter">Ladder Diagram</text>

        <!-- MONITOR -->
        <line x1="500" y1="81" x2="500" y2="120" stroke="#64748b" stroke-width="1.5"/>
        <line x1="440" y1="81" x2="500" y2="81" stroke="#64748b" stroke-width="1.5"/>
        <rect x="400" y="120" width="200" height="32" rx="6" fill="rgba(6,182,212,0.08)" stroke="#06b6d4" stroke-width="1"/>
        <text x="500" y="141" text-anchor="middle" fill="#67d6e8" font-size="11" font-weight="600" font-family="Inter">3. MONITOR — Giám sát</text>
        
        <line x1="460" y1="152" x2="460" y2="172" stroke="#475569" stroke-width="1"/>
        <rect x="390" y="172" width="140" height="24" rx="4" fill="rgba(255,255,255,0.02)" stroke="#334155" stroke-width="1"/>
        <text x="460" y="188" text-anchor="middle" fill="#94a3b8" font-size="9" font-family="Inter">I/O Status</text>
        
        <line x1="580" y1="152" x2="580" y2="172" stroke="#475569" stroke-width="1"/>
        <rect x="510" y="172" width="140" height="24" rx="4" fill="rgba(255,255,255,0.02)" stroke="#334155" stroke-width="1"/>
        <text x="580" y="188" text-anchor="middle" fill="#94a3b8" font-size="9" font-family="Inter">Timer / Counter</text>
        
        <!-- RUN/STOP -->
        <rect x="150" y="230" width="400" height="36" rx="8" fill="rgba(239,68,68,0.08)" stroke="#ef4444" stroke-width="1.5"/>
        <text x="350" y="253" text-anchor="middle" fill="#fca5a5" font-size="12" font-weight="600" font-family="Inter">⚡ Chuyển RUN ↔ STOP: Nhấn giữ OK + ▲ (3 giây)</text>
        
        <!-- Notes -->
        <rect x="100" y="290" width="500" height="70" rx="10" fill="rgba(249,115,22,0.04)" stroke="rgba(249,115,22,0.15)" stroke-width="1"/>
        <text x="350" y="312" text-anchor="middle" fill="#f97316" font-size="11" font-weight="600" font-family="Inter">📝 Ghi nhớ</text>
        <text x="350" y="332" text-anchor="middle" fill="#94a3b8" font-size="10" font-family="Inter">• Phải ở chế độ STOP mới có thể chỉnh sửa chương trình</text>
        <text x="350" y="348" text-anchor="middle" fill="#94a3b8" font-size="10" font-family="Inter">• Chế độ MONITOR cho phép xem trạng thái real-time khi RUN</text>
    </svg>
    <div class="diagram-caption">Hình 3.2 — Cấu trúc menu hệ thống ZEN</div>
</div>
"""
        },
        {
            "title": "Quy trình thao tác cơ bản",
            "type": "theory",
            "content": """
<div class="step-card">
    <div class="step-card__num">1</div>
    <div class="step-card__content">
        <div class="step-card__title">Cấp nguồn cho ZEN</div>
        <div class="step-card__desc">Nối đúng nguồn (AC hoặc DC), đèn Power sáng, LCD hiển thị.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">2</div>
    <div class="step-card__content">
        <div class="step-card__title">Chuyển sang STOP mode</div>
        <div class="step-card__desc">Nhấn giữ OK + ▲ (3 giây) nếu đang ở RUN → LCD hiển thị "STOP".</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">3</div>
    <div class="step-card__content">
        <div class="step-card__title">Vào Menu chính</div>
        <div class="step-card__desc">Nhấn OK → Hiển thị menu: PARAMETER / PROGRAM / MONITOR.</div>
    </div>
</div>
<div class="step-card">
    <div class="step-card__num">4</div>
    <div class="step-card__content">
        <div class="step-card__title">Chọn mục cần thao tác</div>
        <div class="step-card__desc">Dùng ▲/▼ để chọn, OK để xác nhận, ESC để quay lại.</div>
    </div>
</div>
"""
        }
    ]
}
