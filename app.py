"""
Giáo Trình Đào Tạo & Điều Chỉnh Omron ZEN
Flask Web Application
"""
from flask import Flask, render_template, send_from_directory, abort, session, redirect, url_for, request
from functools import wraps
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'giaotrinh-zen-secret-2026'

# Import all chapters
from content import get_all_chapters, get_chapter

# PDF directory
PDF_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pdfs')

# --- Authentication ---
USERS = {
    'admin': '2810'
}


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('logged_in'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Trang đăng nhập"""
    if session.get('logged_in'):
        return redirect(url_for('index'))
    
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        if username in USERS and USERS[username] == password:
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('index'))
        else:
            error = 'Tên đăng nhập hoặc mật khẩu không đúng!'
    
    return render_template('login.html', error=error)


@app.route('/logout')
def logout():
    """Đăng xuất"""
    session.clear()
    return redirect(url_for('login'))


@app.route('/')
@login_required
def index():
    """Trang chủ - Danh sách chương"""
    chapters = get_all_chapters()
    return render_template('index.html', chapters=chapters)


@app.route('/chapter/<int:chapter_id>')
@login_required
def chapter(chapter_id):
    """Hiển thị nội dung chương"""
    ch = get_chapter(chapter_id)
    if ch is None:
        abort(404)
    
    chapters = get_all_chapters()
    prev_ch = get_chapter(chapter_id - 1)
    next_ch = get_chapter(chapter_id + 1)
    
    return render_template(
        'chapter.html',
        chapter=ch,
        chapters=chapters,
        prev_chapter=prev_ch,
        next_chapter=next_ch
    )


@app.route('/pdf/<path:filename>')
@login_required
def serve_pdf(filename):
    """Serve PDF files for download"""
    if not os.path.exists(PDF_DIR):
        abort(404)
    return send_from_directory(PDF_DIR, filename, as_attachment=True)


@app.errorhandler(404)
def page_not_found(e):
    return render_template('index.html', chapters=get_all_chapters(), error="Không tìm thấy trang này"), 404


if __name__ == '__main__':
    # Move PDFs to pdfs/ subfolder if needed
    if not os.path.exists(PDF_DIR):
        os.makedirs(PDF_DIR, exist_ok=True)
    
    # Auto-move PDF files from root to pdfs/
    root_dir = os.path.dirname(os.path.abspath(__file__))
    for f in os.listdir(root_dir):
        if f.lower().endswith('.pdf'):
            src = os.path.join(root_dir, f)
            dst = os.path.join(PDF_DIR, f)
            if not os.path.exists(dst):
                import shutil
                shutil.move(src, dst)
                print(f"  [PDF] Moved {f} -> pdfs/")
    
    print("  [ZEN] Giao Trinh Omron ZEN")
    print("  [URL] http://localhost:5000")
    print()
    app.run(debug=True, host='0.0.0.0', port=5000)
