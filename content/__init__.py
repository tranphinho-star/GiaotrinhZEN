"""
Content package - Quản lý nội dung các chương giáo trình
"""

from content.chapter1 import chapter as ch1
from content.chapter2 import chapter as ch2
from content.chapter3 import chapter as ch3
from content.chapter4 import chapter as ch4
from content.chapter5 import chapter as ch5
from content.chapter6 import chapter as ch6
from content.chapter7 import chapter as ch7
from content.chapter8 import chapter as ch8
from content.chapter9 import chapter as ch9
from content.chapter10 import chapter as ch10

ALL_CHAPTERS = [ch1, ch2, ch3, ch4, ch5, ch6, ch7, ch8, ch9, ch10]


def get_all_chapters():
    """Trả về danh sách tất cả chương (thông tin tóm tắt)"""
    return [
        {
            "id": ch["id"],
            "title": ch["title"],
            "icon": ch["icon"],
            "description": ch["description"]
        }
        for ch in ALL_CHAPTERS
    ]


def get_chapter(chapter_id):
    """Trả về nội dung đầy đủ của 1 chương"""
    for ch in ALL_CHAPTERS:
        if ch["id"] == chapter_id:
            return ch
    return None
