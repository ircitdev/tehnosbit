import re
import os

files_to_fix = [
    'catalog.html',
    'dostavka.html', 
    'garantiya.html',
    'otzyvy.html',
    'about.html',
    'kontakty.html'
]

# Новый правильный footer с обновлённой навигацией
correct_footer = '''    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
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
                    <p><a href="tel:+79608889944">+7 960 888 99 44</a> | <a href="mailto:tsbt@yandex.ru">tsbt@yandex.ru</a></p>
                    <a href="https://t.me/tehnosbyt" target="_blank" class="btn btn-primary btn-sm">Telegram</a>
                </div>
            </div>

            <div class="footer-bottom">
                <p>&copy; 2007–2025 Техносбыт. Все права защищены.</p>
                <p>ИП Гуляев Алексей Геннадьевич | ИНН: 344806069023</p>
            </div>
        </div>
    </footer>'''

for filename in files_to_fix:
    if not os.path.exists(filename):
        print(f"⚠️  {filename} не найден")
        continue
    
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Находим начало footer и конец footer
    footer_start = content.find('<footer class="footer">')
    footer_end = content.find('</footer>') + len('</footer>')
    
    if footer_start == -1 or footer_end == -1:
        print(f"⚠️  {filename}: footer не найден")
        continue
    
    # Заменяем весь footer
    new_content = content[:footer_start] + correct_footer + content[footer_end:]
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"✅ {filename}: footer исправлен")

print("\n✅ Все footer'ы исправлены!")
