/**
 * Техносбыт - Modern JavaScript Functional
 */

document.addEventListener('DOMContentLoaded', function() {
    initMobileMenu();
    initFAQ();
    initSmoothScroll();
    initPhoneMask();
    initScrollReveal(); // Новая анимация скролла
    initOffersSlider();
    initHeaderGlass(); // Эффект стекла для хедера
});

/**
 * Анимация при скролле (Scroll Reveal)
 */
function initScrollReveal() {
    const reveals = document.querySelectorAll('.reveal, .reveal-left, .reveal-right, .stagger-animation > *');

    const revealOptions = {
        threshold: 0.15, // Элемент должен быть виден на 15%
        rootMargin: "0px 0px -50px 0px"
    };

    const revealOnScroll = new IntersectionObserver(function(entries, observer) {
        entries.forEach(entry => {
            if (!entry.isIntersecting) return;
            
            // Добавляем класс active
            entry.target.classList.add('active');
            
            // Если это элемент внутри staggered списка, добавляем задержку через CSS переменную
            if(entry.target.parentElement.classList.contains('stagger-animation')) {
                // Логика задержки обрабатывается в CSS через nth-child,
                // но здесь мы просто активируем элемент
            }
            
            observer.unobserve(entry.target); // Анимируем только один раз
        });
    }, revealOptions);

    reveals.forEach(reveal => {
        revealOnScroll.observe(reveal);
    });
}

/**
 * Умный хедер с эффектом стекла
 */
function initHeaderGlass() {
    const header = document.querySelector('.header');
    
    window.addEventListener('scroll', () => {
        if (window.scrollY > 20) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });
}

/**
 * Мобильное меню
 */
function initMobileMenu() {
    const menuToggle = document.querySelector('.menu-toggle');
    const nav = document.querySelector('.nav');
    const body = document.body;

    if (!menuToggle) return;

    menuToggle.addEventListener('click', () => {
        menuToggle.classList.toggle('active');
        nav.classList.toggle('active');
        body.style.overflow = nav.classList.contains('active') ? 'hidden' : '';
    });

    // Закрытие при клике на ссылку
    nav.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', () => {
            menuToggle.classList.remove('active');
            nav.classList.remove('active');
            body.style.overflow = '';
        });
    });
}

/**
 * FAQ Аккордеон
 */
function initFAQ() {
    const items = document.querySelectorAll('.faq-item');
    items.forEach(item => {
        const btn = item.querySelector('.faq-question');
        if(!btn) return;
        
        btn.addEventListener('click', () => {
            const isOpen = item.classList.contains('active');
            items.forEach(i => i.classList.remove('active'));
            if (!isOpen) item.classList.add('active');
        });
    });
}

/**
 * Плавный скролл
 */
function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                const headerOffset = 80;
                const elementPosition = target.getBoundingClientRect().top;
                const offsetPosition = elementPosition + window.pageYOffset - headerOffset;

                window.scrollTo({
                    top: offsetPosition,
                    behavior: "smooth"
                });
            }
        });
    });
}

/**
 * Маска телефона
 */
function initPhoneMask() {
    const inputs = document.querySelectorAll('input[type="tel"]');
    inputs.forEach(input => {
        input.addEventListener('input', e => {
            let x = e.target.value.replace(/\D/g, '').match(/(\d{0,1})(\d{0,3})(\d{0,3})(\d{0,2})(\d{0,2})/);
            if (!x[2]) { e.target.value = x[1] ? '+7' : ''; return; }
            e.target.value = !x[3] ? `+7 (${x[2]}` : `+7 (${x[2]}) ${x[3]}` + (x[4] ? `-${x[4]}` : '') + (x[5] ? `-${x[5]}` : '');
        });
    });
}

/**
 * Валидация форм (базовая)
 */
function initFormValidation() {
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', e => {
            e.preventDefault();
            // Имитация отправки
            const btn = form.querySelector('button[type="submit"]');
            const originalText = btn.innerHTML;
            
            btn.innerHTML = 'Отправлено!';
            btn.style.background = '#10B981'; // Green
            
            setTimeout(() => {
                btn.innerHTML = originalText;
                btn.style.background = '';
                form.reset();
            }, 3000);
        });
    });
}

/**
 * Слайдер предложений
 */
function initOffersSlider() {
    const slider = document.getElementById('offersSlider');
    const prev = document.querySelector('.offers-slider-prev');
    const next = document.querySelector('.offers-slider-next');
    
    if(!slider) return;

    const scrollAmount = 240; 

    if(next) next.addEventListener('click', () => slider.scrollBy({left: scrollAmount, behavior: 'smooth'}));
    if(prev) prev.addEventListener('click', () => slider.scrollBy({left: -scrollAmount, behavior: 'smooth'}));
}