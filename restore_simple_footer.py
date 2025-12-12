import os
import re

# Простая структура для блока "footer-contacts" как на хостинге
simple_contact_block = '''                <div class="footer-contacts">
                    <h4>Контакты</h4>
                    <p><strong>Магазин на Энгельса:</strong><br>
                    ул. Энгельса, 15, Михайловка, Волгоградская обл., 403343<br>
                    <small>Пн-Сб: 9:00 – 19:00</small></p>
                    <p><strong>Магазин на Торговой:</strong><br>
                    ул. Торговая, 59, Михайловка, Волгоградская обл., 403348<br>
                    <small>Пн-Сб: 9:00 – 18:00</small></p>
                    <p><a href="tel:+79608889944">+7 960 888 99 44</a> | <a href="mailto:tsbt@yandex.ru">tsbt@yandex.ru</a></p>
                    <p><a href="about.html">О компании</a> | <a href="kontakty.html">Контакты</a></p>
                    <a href="https://t.me/tehnosbyt" target="_blank" class="btn btn-primary btn-sm">Telegram</a>
                </div>'''

# Паттерн для поиска блока "footer-contacts"
pattern = re.compile(
    r'<div class="footer-contacts">.*?</div>',
    re.DOTALL
)

files_to_fix = ['catalog.html', 'dostavka.html', 'garantiya.html', 'otzyvy.html', 'about.html', 'kontakty.html']
updated = []
errors = []

for filename in files_to_fix:
    if not os.path.exists(filename):
        errors.append(f"{filename} (не найден)")
        continue
        
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Ищем блок "footer-contacts"
    match = pattern.search(content)
    
    if match:
        # Заменяем на простую структуру
        new_content = content[:match.start()] + simple_contact_block + content[match.end():]
        
        # Сохраняем
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        updated.append(filename)
        print(f"✅ {filename}: Восстановлена простая структура футера")
    else:
        errors.append(f"{filename} (блок не найден)")
        print(f"⚠️ {filename}: Блок 'footer-contacts' не найден")

print(f"\n📊 Итого: обновлено {len(updated)} из {len(files_to_fix)} файлов")
if errors:
    print(f"⚠️ Проблемы: {', '.join(errors)}")
