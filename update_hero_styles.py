import re

# Читаем файл
with open('css/styles.css', 'r', encoding='utf-8') as f:
    content = f.read()

# Новый блок Hero стилей
new_hero_section = '''   HERO SECTION (MODERN)
   ======================================== */
.hero {
    position: relative;
    background: radial-gradient(circle at top right, #fff1f2 0%, #fff 40%, #f1f5f9 100%);
    overflow: hidden;
    min-height: 100vh;
    display: flex;
    align-items: center;
    padding-top: 70px;
}

/* Декоративные элементы */
.hero::before {
    content: '';
    position: absolute;
    top: -10%;
    right: -5%;
    width: 600px;
    height: 600px;
    background: linear-gradient(135deg, rgba(225, 29, 72, 0.05), rgba(255, 255, 255, 0));
    border-radius: 50%;
    filter: blur(60px);
    z-index: 0;
    animation: float 10s ease-in-out infinite;
}

/* Hero с фоновым изображением - только для мобильных */
@media (min-width: 769px) {
    .hero-with-bg {
        background-image: none !important;
    }
}

@media (max-width: 768px) {
    .hero-with-bg {
        min-height: 30vh;
        background-size: contain;
        background-position: top;
        background-repeat: no-repeat;
        padding: 32vh 0 30px;
    }

    .hero-with-bg .hero-content {
        position: relative;
        z-index: 1;
    }
}

.hero-bg {
    position: absolute;
    top: 0;
    right: 0;
    bottom: 0;
    width: 50%;
    background-size: cover;
    background-position: center;
    opacity: 0.1;
}

.hero-inner {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4rem;
    align-items: center;
    position: relative;
    z-index: 1;
}

.hero-content {
    max-width: 600px;
    position: relative;
    z-index: 1;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 1rem;
    background: var(--primary-light);
    color: var(--primary);
    font-weight: 600;
    font-size: 0.875rem;
    border-radius: var(--radius-full);
    margin-bottom: 1.5rem;
}

/* Белая плашка для hero с фоном */
.hero-badge-white {
    background: rgba(255, 255, 255, 0.95);
    color: var(--primary);
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.5);
}

.hero-badge-white svg {
    stroke: var(--primary);
}

.hero-title {
    font-size: 3.5rem;
    line-height: 1.1;
    margin-bottom: 1.5rem;
    background: linear-gradient(135deg, var(--gray-900) 0%, var(--gray-700) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-title span {
    color: var(--primary);
    -webkit-text-fill-color: var(--primary);
}

.hero-subtitle {
    font-size: 1.25rem;
    color: var(--gray-600);
    margin-bottom: 2.5rem;
    max-width: 500px;
}

.hero-buttons {
    display: flex;
    gap: 1rem;
    flex-wrap: wrap;
}

.hero-image {
    position: relative;
}

.hero-image img {
    border-radius: 24px;
    box-shadow: 20px 20px 60px rgba(0,0,0,0.1), -20px -20px 60px rgba(255,255,255,0.8);
    transform: perspective(1000px) rotateY(-5deg);
    transition: transform 0.5s ease;
}

.hero-image:hover img {
    transform: perspective(1000px) rotateY(0deg) scale(1.02);
}

/* Плавающие бейджи */
.floating-badge {
    position: absolute;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(8px);
    padding: 12px 20px;
    border-radius: 16px;
    box-shadow: var(--shadow-lg);
    display: flex;
    align-items: center;
    gap: 12px;
    font-weight: 600;
    font-size: 0.9rem;
    z-index: 3;
    animation: float 6s ease-in-out infinite;
}

.fb-1 { 
    top: 20%; 
    left: -30px; 
    animation-delay: 0s; 
}

.fb-2 { 
    bottom: 15%; 
    right: -30px; 
    animation-delay: 3s; 
}

.icon-box {
    width: 40px;
    height: 40px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 1.2rem;
}

@media (max-width: 992px) {
    .hero-inner { 
        grid-template-columns: 1fr; 
        text-align: center; 
    }
    
    .hero-content { 
        margin: 0 auto; 
    }
    
    .hero-buttons { 
        justify-content: center; 
    }
    
    .hero-image { 
        display: none; 
    }
    
    .floating-badge {
        position: static;
        margin: 10px 0;
        display: inline-flex;
    }
    
    .fb-1, .fb-2 {
        animation: none;
    }
}'''

# Находим и заменяем старый блок Hero
# Ищем от "HERO СЕКЦИЯ" до следующего блока комментария с ===
pattern = re.compile(
    r'HERO СЕКЦИЯ\s*========================================\s*\*/.*?(?=/\*\s*========================================)',
    re.DOTALL
)

match = pattern.search(content)

if match:
    new_content = content[:match.start()] + new_hero_section + '\n\n/* ========================================'+ content[match.end():]
    
    with open('css/styles.css', 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print("✅ Hero стили успешно обновлены!")
    print(f"Позиция: строка {content[:match.start()].count(chr(10)) + 1}")
else:
    print("⚠️ Блок Hero не найден")
