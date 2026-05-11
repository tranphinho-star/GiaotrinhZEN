"""
Build static HTML site from Flask app data for GitHub Pages.
Generates all pages into docs/ folder.
"""
import os
import shutil
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from content import get_all_chapters, get_chapter

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'docs')


def build():
    """Build static HTML site into docs/ folder."""
    # Clean and create output directory
    if os.path.exists(OUTPUT_DIR):
        shutil.rmtree(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR)

    # Copy static assets
    static_src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')
    static_dst = os.path.join(OUTPUT_DIR, 'static')
    shutil.copytree(static_src, static_dst)

    chapters = get_all_chapters()

    # --- Build login.html (landing page) ---
    build_login_page()

    # --- Build index.html (chapters list) ---
    build_index_page(chapters)

    # --- Build each chapter page ---
    for ch_summary in chapters:
        ch = get_chapter(ch_summary['id'])
        build_chapter_page(ch, chapters)

    # Create .nojekyll for GitHub Pages
    with open(os.path.join(OUTPUT_DIR, '.nojekyll'), 'w') as f:
        pass

    print(f"\n  [BUILD] Static site generated in: {OUTPUT_DIR}")
    print(f"  [FILES] {count_files(OUTPUT_DIR)} files created")
    print(f"  [DONE]  Ready for GitHub Pages!\n")


def count_files(path):
    count = 0
    for _, _, files in os.walk(path):
        count += len(files)
    return count


def get_base_html(title, content, active_page='index', show_navbar=True):
    """Generate base HTML wrapper."""
    navbar_html = ''
    if show_navbar:
        index_active = 'navbar__link--active' if active_page == 'index' else ''
        chapter_active = 'navbar__link--active' if active_page == 'chapter' else ''
        navbar_html = f'''
    <!-- Navbar -->
    <nav class="navbar">
        <button class="menu-toggle" id="menuToggle" aria-label="Toggle menu">☰</button>
        <a href="index.html" class="navbar__brand">
            <span class="logo-icon">ZEN</span>
            <span>Giáo Trình Omron ZEN</span>
        </a>
        <div class="navbar__nav">
            <a href="index.html" class="navbar__link {index_active}">Trang chủ</a>
            <a href="chapter-1.html" class="navbar__link {chapter_active}">Bắt đầu học</a>
            <a href="login.html" class="navbar__link navbar__link--logout" title="Đăng xuất">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 4px;">
                    <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path>
                    <polyline points="16 17 21 12 16 7"></polyline>
                    <line x1="21" y1="12" x2="9" y2="12"></line>
                </svg>
                Đăng xuất
            </a>
        </div>
    </nav>'''

    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Giáo trình đào tạo lập trình và điều chỉnh PLC Omron ZEN - 10 chương từ cơ bản đến nâng cao.">
    <title>{title}</title>
    <link rel="stylesheet" href="static/css/style.css">
    <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>⚡</text></svg>">
</head>
<body>
    <!-- Particles Background -->
    <div class="particles" id="particles"></div>
{navbar_html}

    {content}

    <!-- Footer -->
    <footer class="footer">
        <p>© 2026 Giáo Trình Đào Tạo Omron ZEN. Được xây dựng phục vụ đào tạo nội bộ ⚡</p>
    </footer>

    <script src="static/js/app.js"></script>
</body>
</html>
'''


def build_login_page():
    """Build the login page (static version with JS-based auth)."""
    login_html = '''<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Đăng nhập - Giáo trình đào tạo lập trình Omron ZEN">
    <title>Đăng Nhập - Giáo Trình Omron ZEN</title>
    <link rel="stylesheet" href="static/css/style.css">
    <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>⚡</text></svg>">
</head>
<body class="login-page">
    <!-- Particles Background -->
    <div class="particles" id="particles"></div>

    <!-- Animated Orbs -->
    <div class="login-orb login-orb--1"></div>
    <div class="login-orb login-orb--2"></div>
    <div class="login-orb login-orb--3"></div>

    <div class="login-wrapper">
        <div class="login-card">
            <!-- Logo -->
            <div class="login-logo">
                <div class="login-logo__icon">ZEN</div>
                <h1 class="login-logo__title">Giáo Trình Omron ZEN</h1>
                <p class="login-logo__subtitle">Đào Tạo & Điều Chỉnh PLC</p>
            </div>

            <!-- Login Form -->
            <form class="login-form" id="loginForm" onsubmit="return handleLogin(event)">
                <div class="login-alert" id="loginAlert" style="display:none;">
                    <span class="login-alert__icon">⚠️</span>
                    <span id="alertText"></span>
                </div>

                <div class="login-field">
                    <label for="username" class="login-field__label">Tên đăng nhập</label>
                    <div class="login-field__input-wrap">
                        <span class="login-field__icon">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                                <circle cx="12" cy="7" r="4"></circle>
                            </svg>
                        </span>
                        <input type="text" id="username" name="username" placeholder="Nhập tên đăng nhập" required autocomplete="username" autofocus>
                    </div>
                </div>

                <div class="login-field">
                    <label for="password" class="login-field__label">Mật khẩu</label>
                    <div class="login-field__input-wrap">
                        <span class="login-field__icon">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                                <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                            </svg>
                        </span>
                        <input type="password" id="password" name="password" placeholder="Nhập mật khẩu" required autocomplete="current-password">
                        <button type="button" class="login-field__toggle" id="togglePassword" aria-label="Hiện mật khẩu">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="eye-icon">
                                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                                <circle cx="12" cy="12" r="3"></circle>
                            </svg>
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="eye-off-icon" style="display:none;">
                                <path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"></path>
                                <line x1="1" y1="1" x2="23" y2="23"></line>
                            </svg>
                        </button>
                    </div>
                </div>

                <button type="submit" class="login-btn" id="loginBtn">
                    <span class="login-btn__text">Đăng Nhập</span>
                    <span class="login-btn__icon">→</span>
                </button>
            </form>

            <!-- Footer -->
            <div class="login-footer">
                <span class="login-footer__dot"></span>
                Hệ thống đào tạo nội bộ
            </div>
        </div>
    </div>

    <script>
        // Check if already logged in
        if (sessionStorage.getItem('zen_logged_in') === 'true') {
            window.location.href = 'index.html';
        }

        // Toggle password visibility
        const toggleBtn = document.getElementById('togglePassword');
        const passwordInput = document.getElementById('password');
        if (toggleBtn) {
            toggleBtn.addEventListener('click', function() {
                const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
                passwordInput.setAttribute('type', type);
                const eyeIcon = this.querySelector('.eye-icon');
                const eyeOffIcon = this.querySelector('.eye-off-icon');
                if (type === 'text') {
                    eyeIcon.style.display = 'none';
                    eyeOffIcon.style.display = 'block';
                } else {
                    eyeIcon.style.display = 'block';
                    eyeOffIcon.style.display = 'none';
                }
            });
        }

        function handleLogin(e) {
            e.preventDefault();
            const username = document.getElementById('username').value.trim();
            const password = document.getElementById('password').value;
            
            if (username === 'admin' && password === '2810') {
                sessionStorage.setItem('zen_logged_in', 'true');
                const btn = document.getElementById('loginBtn');
                btn.classList.add('login-btn--loading');
                btn.querySelector('.login-btn__text').textContent = 'Đang xác thực...';
                setTimeout(function() {
                    window.location.href = 'index.html';
                }, 600);
            } else {
                const alert = document.getElementById('loginAlert');
                const alertText = document.getElementById('alertText');
                alertText.textContent = 'Tên đăng nhập hoặc mật khẩu không đúng!';
                alert.style.display = 'flex';
                alert.style.opacity = '1';
                alert.style.transform = 'translateY(0)';
                setTimeout(function() {
                    alert.style.opacity = '0';
                    alert.style.transform = 'translateY(-10px)';
                    setTimeout(function() { alert.style.display = 'none'; }, 300);
                }, 4000);
            }
            return false;
        }

        // Create floating particles
        const particles = document.getElementById('particles');
        if (particles) {
            for (let i = 0; i < 30; i++) {
                const particle = document.createElement('div');
                particle.className = 'particle';
                particle.style.cssText = 'left:' + (Math.random()*100) + '%;top:' + (Math.random()*100) + '%;animation-delay:' + (Math.random()*5) + 's;animation-duration:' + (3+Math.random()*4) + 's;';
                particles.appendChild(particle);
            }
        }
    </script>
</body>
</html>
'''
    filepath = os.path.join(OUTPUT_DIR, 'login.html')
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(login_html)
    print(f"  [PAGE] login.html")


def build_index_page(chapters):
    """Build the main index page with chapter listing."""
    cards_html = ''
    for i, ch in enumerate(chapters):
        cards_html += f'''
        <a href="chapter-{ch['id']}.html" class="chapter-card" style="animation-delay: {i * 0.08}s">
            <div class="chapter-card__icon">{ch['icon']}</div>
            <div class="chapter-card__number">Chương {ch['id']}</div>
            <div class="chapter-card__title">{ch['title']}</div>
            <div class="chapter-card__desc">{ch['description']}</div>
            <div class="chapter-card__arrow">Bắt đầu học →</div>
        </a>'''

    content = f'''
<!-- Hero Section -->
<section class="hero">
    <div class="hero__badge">
        <span class="dot"></span>
        Phiên bản 2026 — Giáo trình đào tạo nội bộ
    </div>
    <h1 class="hero__title">
        Đào Tạo Lập Trình<br>
        <span class="gradient-text">Omron ZEN</span>
    </h1>
    <p class="hero__subtitle">
        Giáo trình toàn diện gồm 10 chương — từ giới thiệu phần cứng, lập trình Ladder Logic,
        đến ứng dụng Timer/Counter và phần mềm ZEN Support Software.
        Mỗi chương có sơ đồ minh họa chi tiết và bài tập thực hành.
    </p>
    <div class="hero__stats">
        <div class="hero__stat">
            <div class="hero__stat-number">10</div>
            <div class="hero__stat-label">Chương</div>
        </div>
        <div class="hero__stat">
            <div class="hero__stat-number">50+</div>
            <div class="hero__stat-label">Sơ đồ</div>
        </div>
        <div class="hero__stat">
            <div class="hero__stat-number">20+</div>
            <div class="hero__stat-label">Bài tập</div>
        </div>
    </div>
</section>

<!-- Chapters Grid -->
<section class="chapters-section">
    <div class="section-header">
        <h2 class="section-header__title">📚 Danh sách chương</h2>
        <p class="section-header__subtitle">Chọn chương để bắt đầu học. Khuyến khích học theo thứ tự từ chương 1.</p>
    </div>
    <div class="chapters-grid">
        {cards_html}
    </div>
</section>'''

    page_html = get_base_html('Giáo Trình Đào Tạo Omron ZEN', content, active_page='index')
    # Add auth check script
    page_html = page_html.replace('</head>', '''    <script>
        if (sessionStorage.getItem('zen_logged_in') !== 'true') {
            window.location.href = 'login.html';
        }
    </script>
</head>''')

    filepath = os.path.join(OUTPUT_DIR, 'index.html')
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(page_html)
    print(f"  [PAGE] index.html")


def build_chapter_page(chapter, chapters):
    """Build a chapter page."""
    ch_id = chapter['id']

    # Sidebar
    sidebar_items = ''
    for ch in chapters:
        active_class = 'sidebar__link--active' if ch['id'] == ch_id else ''
        sidebar_items += f'''
            <li>
                <a href="chapter-{ch['id']}.html" class="sidebar__link {active_class}">
                    <span class="sidebar__link-num">{ch['id']}</span>
                    <span class="sidebar__link-icon">{ch['icon']}</span>
                    <span>{ch['title']}</span>
                </a>
            </li>'''

    # Sections content
    sections_html = ''
    for section in chapter['sections']:
        icon = '📄'
        if section['type'] == 'theory':
            icon = '📘'
        elif section['type'] == 'diagram':
            icon = '📐'
        elif section['type'] == 'exercise':
            icon = '✏️'
        elif section['type'] == 'note':
            icon = '💡'

        title_html = ''
        if section.get('title'):
            title_html = f'''
            <h2 class="section-title">
                <span class="section-title__icon section-title__icon--{section['type']}">
                    {icon}
                </span>
                {section['title']}
            </h2>'''

        sections_html += f'''
        <div class="content-section">
            {title_html}
            <div class="content-body">
                {section['content']}
            </div>
        </div>'''

    # Prev/Next navigation
    prev_ch = get_chapter(ch_id - 1)
    next_ch = get_chapter(ch_id + 1)

    prev_html = f'''
            <a href="chapter-{prev_ch['id']}.html" class="chapter-nav__item">
                <span class="chapter-nav__label">← Chương trước</span>
                <span class="chapter-nav__title">{prev_ch['title']}</span>
            </a>''' if prev_ch else '<div class="chapter-nav__item" style="visibility:hidden"></div>'

    next_html = f'''
            <a href="chapter-{next_ch['id']}.html" class="chapter-nav__item chapter-nav__item--next">
                <span class="chapter-nav__label">Chương tiếp →</span>
                <span class="chapter-nav__title">{next_ch['title']}</span>
            </a>''' if next_ch else '<div class="chapter-nav__item" style="visibility:hidden"></div>'

    content = f'''
<!-- Sidebar Overlay (mobile) -->
<div class="sidebar-overlay" id="sidebarOverlay"></div>

<div class="chapter-layout">
    <!-- Sidebar -->
    <aside class="sidebar" id="sidebar">
        <div class="sidebar__title">Mục lục</div>
        <ul class="sidebar__list">
            {sidebar_items}
        </ul>
    </aside>

    <!-- Content -->
    <main class="chapter-content">
        <!-- Header -->
        <div class="chapter-content__header">
            <div class="chapter-content__badge">📖 Chương {ch_id}</div>
            <h1 class="chapter-content__title">{chapter['title']}</h1>
            <p class="chapter-content__desc">{chapter['description']}</p>
        </div>

        <!-- Sections -->
        {sections_html}

        <!-- Prev/Next Navigation -->
        <div class="chapter-nav">
            {prev_html}
            {next_html}
        </div>
    </main>
</div>'''

    title = f"Chương {ch_id}: {chapter['title']} — Giáo Trình Omron ZEN"
    page_html = get_base_html(title, content, active_page='chapter')
    # Add auth check script
    page_html = page_html.replace('</head>', '''    <script>
        if (sessionStorage.getItem('zen_logged_in') !== 'true') {
            window.location.href = 'login.html';
        }
    </script>
</head>''')

    filepath = os.path.join(OUTPUT_DIR, f'chapter-{ch_id}.html')
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(page_html)
    print(f"  [PAGE] chapter-{ch_id}.html")


if __name__ == '__main__':
    print("\n  [ZEN] Building static site for GitHub Pages...\n")
    build()
