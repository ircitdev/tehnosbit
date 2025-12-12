import os
import re

# Новая структура для блока с классом "footer-contacts"
new_contact_block = '''                <div class="footer-contacts">
                    <h4>Контакты</h4>
                    <ul>
                        <li>
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>
                            </svg>
                            <a href="tel:+79608889944">+7 960 888 99 44</a>
                        </li>
                        <li>
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/>
                                <polyline points="22,6 12,13 2,6"/>
                            </svg>
                            <a href="mailto:tsbt@yandex.ru">tsbt@yandex.ru</a>
                        </li>
                        <li style="margin-top: 10px; font-weight: 600;">
                            <span>Магазин на Энгельса:</span>
                        </li>
                        <li style="padding-left: 20px; font-size: 0.9em;">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
                                <circle cx="12" cy="10" r="3"/>
                            </svg>
                            <span>ул. Энгельса, 15, Михайловка, 403343</span>
                        </li>
                        <li style="padding-left: 20px; font-size: 0.9em;">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <circle cx="12" cy="12" r="10"/>
                                <polyline points="12,6 12,12 16,14"/>
                            </svg>
                            <span>Пн-Сб: 9:00 – 19:00</span>
                        </li>
                        <li style="margin-top: 10px; font-weight: 600;">
                            <span>Магазин на Торговой:</span>
                        </li>
                        <li style="padding-left: 20px; font-size: 0.9em;">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
                                <circle cx="12" cy="10" r="3"/>
                            </svg>
                            <span>ул. Торговая, 59, Михайловка, 403348</span>
                        </li>
                        <li style="padding-left: 20px; font-size: 0.9em;">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <circle cx="12" cy="12" r="10"/>
                                <polyline points="12,6 12,12 16,14"/>
                            </svg>
                            <span>Пн-Сб: 9:00 – 18:00</span>
                        </li>
                        <li style="margin-top: 15px;">
                            <a href="about.html">О компании</a>
                        </li>
                        <li>
                            <a href="kontakty.html">Контакты</a>
                        </li>
                    </ul>
                </div>'''

# Паттерн для поиска текущего блока "footer-contacts"
pattern = re.compile(
    r'<div class="footer-contacts">\s*<h4>Контакты</h4>.*?</ul>\s*</div>',
    re.DOTALL
)

files_to_update = ['about.html', 'catalog.html', 'docs.html', 'dostavka.html', 'garantiya.html', 'kontakty.html', 'otzyvy.html']
updated = []
errors = []

for filename in files_to_update:
    if not os.path.exists(filename):
        errors.append(f"{filename} (не найден)")
        continue
        
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Ищем блок "footer-contacts"
    match = pattern.search(content)
    
    if match:
        # Заменяем
        new_content = content[:match.start()] + new_contact_block + content[match.end():]
        
        # Сохраняем
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        updated.append(filename)
        print(f"✅ {filename}: Блок 'footer-contacts' обновлен")
    else:
        errors.append(f"{filename} (блок не найден)")
        print(f"⚠️ {filename}: Блок 'footer-contacts' не найден")

print(f"\n📊 Итого: обновлено {len(updated)} из {len(files_to_update)} файлов")
if errors:
    print(f"⚠️ Проблемы: {', '.join(errors)}")
