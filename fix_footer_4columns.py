import os
import re

# Правильная 4-колоночная структура как на хостинге
correct_footer_grid = '''            <div class="footer-grid">
                <div class="footer-brand">
                    <a href="index.html" class="logo">
                        Техно<span>Сбыт</span>
                    </a>
                    <p>Комиссионный магазин техники в Михайловке. Покупка, продажа и обмен с 2007 года.</p>
                </div>

                <div class="footer-nav">
                    <h4>Покупателям</h4>
                    <ul>
                        <li><a href="catalog.html">Каталог</a></li>
                        <li><a href="techno-select.html">TechnoSelect</a></li>
                        <li><a href="dostavka.html">Доставка</a></li>
                        <li><a href="garantiya.html">Гарантия</a></li>
                    </ul>
                </div>

                <div class="footer-nav">
                    <h4>Продавцам</h4>
                    <ul>
                        <li><a href="skupka.html">Скупка техники</a></li>
                        <li><a href="skupka.html#prices">Цены на скупку</a></li>
                        <li><a href="about.html">О компании</a></li>
                        <li><a href="kontakty.html">Контакты</a></li>
                    </ul>
                </div>

                <div class="footer-contacts">
                    <h4>Контакты</h4>
                    <p><strong>Магазин на Энгельса:</strong><br>
                    ул. Энгельса, 15, Михайловка, 403343<br>
                    <small>Пн-Сб: 9:00–19:00</small></p>
                    <p><strong>Магазин на Торговой:</strong><br>
                    ул. Торговая, 59, Михайловка, 403348<br>
                    <small>Пн-Сб: 9:00–18:00</small></p>
                    <p><a href="tel:+79608889944">+7 960 888 99 44</a></p>
                    <a href="https://t.me/tehnosbyt" target="_blank" class="btn btn-primary btn-sm">Telegram</a>
                </div>
            </div>'''

# Паттерн для поиска всего footer-grid
pattern = re.compile(
    r'<div class="footer-grid">.*?</div>\s*\n\s*</div>',
    re.DOTALL
)

files_to_fix = ['catalog.html', 'dostavka.html', 'garantiya.html', 'otzyvy.html']
updated = []

for filename in files_to_fix:
    if not os.path.exists(filename):
        print(f"⚠️ {filename}: не найден")
        continue
        
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    match = pattern.search(content)
    
    if match:
        # Заменяем весь footer-grid
        new_content = content[:match.start()] + correct_footer_grid + '\n\n            <div class="footer-bottom">' + content[match.end():]
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        updated.append(filename)
        print(f"✅ {filename}: footer-grid восстановлен (4 колонки)")
    else:
        print(f"⚠️ {filename}: footer-grid не найден")

print(f"\n📊 Обновлено: {len(updated)} файлов")
