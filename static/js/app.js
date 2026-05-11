/**
 * Giáo Trình Omron ZEN - Interactive Features
 */

document.addEventListener('DOMContentLoaded', function () {

    // ===================================
    // PARTICLES BACKGROUND
    // ===================================
    (function initParticles() {
        const container = document.getElementById('particles');
        if (!container) return;
        for (let i = 0; i < 25; i++) {
            const p = document.createElement('div');
            p.className = 'particle';
            p.style.left = Math.random() * 100 + '%';
            p.style.top = Math.random() * 100 + '%';
            p.style.animationDelay = (Math.random() * 4) + 's';
            p.style.animationDuration = (3 + Math.random() * 3) + 's';
            container.appendChild(p);
        }
    })();

    // ===================================
    // MOBILE SIDEBAR TOGGLE
    // ===================================
    const menuToggle = document.getElementById('menuToggle');
    const sidebar = document.getElementById('sidebar');
    const sidebarOverlay = document.getElementById('sidebarOverlay');

    if (menuToggle && sidebar) {
        menuToggle.addEventListener('click', function () {
            sidebar.classList.toggle('sidebar--open');
            if (sidebarOverlay) {
                sidebarOverlay.classList.toggle('sidebar-overlay--visible');
            }
        });

        if (sidebarOverlay) {
            sidebarOverlay.addEventListener('click', function () {
                sidebar.classList.remove('sidebar--open');
                sidebarOverlay.classList.remove('sidebar-overlay--visible');
            });
        }
    }

    // ===================================
    // COLLAPSIBLE SECTIONS
    // ===================================
    document.querySelectorAll('.collapsible__header').forEach(function (header) {
        header.addEventListener('click', function () {
            const collapsible = this.closest('.collapsible');
            collapsible.classList.toggle('collapsible--open');
        });
    });

    // ===================================
    // EXERCISE CARD TOGGLE
    // ===================================
    document.querySelectorAll('.exercise-card__header').forEach(function (header) {
        header.addEventListener('click', function () {
            const card = this.closest('.exercise-card');
            card.classList.toggle('exercise-card--open');
        });
    });

    // ===================================
    // SMOOTH SCROLL FOR ANCHOR LINKS
    // ===================================
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ===================================
    // CHAPTER CARD STAGGER ANIMATION
    // ===================================
    document.querySelectorAll('.chapter-card').forEach(function (card, index) {
        card.style.animationDelay = (index * 0.08) + 's';
    });

    // ===================================
    // ACTIVE SIDEBAR LINK SCROLL INTO VIEW
    // ===================================
    const activeLink = document.querySelector('.sidebar__link--active');
    if (activeLink && sidebar) {
        setTimeout(function () {
            activeLink.scrollIntoView({ block: 'center', behavior: 'smooth' });
        }, 300);
    }

    // ===================================
    // SVG DIAGRAM HOVER EFFECTS
    // ===================================
    document.querySelectorAll('.diagram-container svg .hoverable').forEach(function (el) {
        el.addEventListener('mouseenter', function () {
            this.style.filter = 'brightness(1.4) drop-shadow(0 0 8px rgba(249, 115, 22, 0.5))';
        });
        el.addEventListener('mouseleave', function () {
            this.style.filter = '';
        });
    });

    // ===================================
    // OPEN FIRST COLLAPSIBLE BY DEFAULT
    // ===================================
    const firstCollapsible = document.querySelector('.collapsible');
    if (firstCollapsible) {
        firstCollapsible.classList.add('collapsible--open');
    }

});
