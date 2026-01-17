document.addEventListener('DOMContentLoaded', function () {
    const mobileToggle = document.querySelector('.mobile-toggle');
    const navbar = document.querySelector('.navbar');

    if (mobileToggle && navbar) {
        mobileToggle.addEventListener('click', function () {
            navbar.classList.toggle('active');
            mobileToggle.innerHTML = navbar.classList.contains('active') ? '✕' : '☰';
        });
    }

    const categoryToggles = document.querySelectorAll('.sidebar .toggle');
    categoryToggles.forEach(btn => {
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            const parent = this.closest('.cat');
            const menu = parent.querySelector('.sub-menu');
            const arrow = this.querySelector('.arrow');
            if (menu) {
                const isHidden = window.getComputedStyle(menu).display === 'none';
                menu.style.display = isHidden ? 'block' : 'none';
                if (arrow) arrow.style.transform = isHidden ? 'rotate(180deg)' : 'rotate(0deg)';
            }
        });
    });

    document.addEventListener('click', function (e) {
        if (navbar && navbar.classList.contains('active')) {
            if (!navbar.contains(e.target) && !mobileToggle.contains(e.target)) {
                navbar.classList.remove('active');
                mobileToggle.innerHTML = '☰';
            }
        }
    });
});