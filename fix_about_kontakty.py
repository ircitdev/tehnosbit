import os
import re

# Правильная структура для about.html и kontakty.html
correct_footer_structure = '''            <div class="footer-grid">
                <div class="footer-about">
                    <a href="index.html" class="logo">
                        <span class="logo-text">Техносбыт</span>
                    </a>
                    <p>Комиссионный магазин техники в Михайловке. Покупка, продажа и обмен с 2007 года.</p>
                    <div class="footer-social">
                        <a href="https://t.me/tehnosbyt" target="_blank" aria-label="Telegram">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor">
                                <path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/>
                            </svg>
                        </a>
                        <a href="https://vk.com/tehnosbyt" target="_blank" aria-label="ВКонтакте">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor">
                                <path d="M15.684 0H8.316C1.592 0 0 1.592 0 8.316v7.368C0 22.408 1.592 24 8.316 24h7.368C22.408 24 24 22.408 24 15.684V8.316C24 1.592 22.408 0 15.684 0zm3.692 17.123h-1.744c-.66 0-.864-.525-2.05-1.727-1.033-1-1.49-1.135-1.744-1.135-.356 0-.458.102-.458.593v1.575c0 .424-.135.678-1.253.678-1.846 0-3.896-1.12-5.339-3.202-2.17-3.048-2.763-5.331-2.763-5.798 0-.254.102-.491.593-.491h1.744c.44 0 .61.203.78.678.863 2.49 2.303 4.675 2.896 4.675.22 0 .322-.102.322-.66V9.721c-.068-1.186-.695-1.287-.695-1.71 0-.203.17-.407.44-.407h2.744c.373 0 .508.203.508.643v3.473c0 .372.17.508.271.508.22 0 .407-.136.813-.542 1.254-1.406 2.151-3.574 2.151-3.574.119-.254.322-.491.763-.491h1.744c.525 0 .644.27.525.643-.22 1.017-2.354 4.031-2.354 4.031-.186.305-.254.44 0 .78.186.254.796.779 1.203 1.253.745.847 1.32 1.558 1.473 2.05.17.49-.085.744-.576.744z"/>
                            </svg>
                        </a>
                    </div>
                </div>

                <div class="footer-nav">
                    <h4>Навигация</h4>
                    <ul>
                        <li><a href="index.html">Главная</a></li>
                        <li><a href="skupka.html">Скупка техники</a></li>
                        <li><a href="techno-select.html">TechnoSelect</a></li>
                        <li><a href="otzyvy.html">Отзывы</a></li>
                        <li><a href="about.html">О нас</a></li>
                    </ul>
                </div>

                <div class="footer-nav">
                    <h4>Информация</h4>
                    <ul>
                        <li><a href="dostavka.html">Доставка</a></li>
                        <li><a href="garantiya.html">Гарантия</a></li>
                        <li><a href="kontakty.html">Контакты</a></li>
                        <li><a href="privacy-policy.html">Политика конфиденциальности</a></li>
                    </ul>
                </div>

                <div class="footer-contacts">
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
                        <li>
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
                                <circle cx="12" cy="10" r="3"/>
                            </svg>
                            <span>ул. Энгельса, 15, Михайловка, 403343</span>
                        </li>
                        <li>
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <circle cx="12" cy="12" r="10"/>
                                <polyline points="12,6 12,12 16,14"/>
                            </svg>
                            <span>Пн-Сб: 9:00 – 19:00</span>
                        </li>
                    </ul>
                </div>
            </div>'''

pattern = re.compile(
    r'<div class="footer-grid">.*?</div>\s*\n\s*</div>',
    re.DOTALL
)

files = ['about.html', 'kontakty.html']

for filename in files:
    if not os.path.exists(filename):
        continue
        
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    match = pattern.search(content)
    
    if match:
        new_content = content[:match.start()] + correct_footer_structure + '\n\n            <div class="footer-bottom">' + content[match.end():]
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"✅ {filename}: футер восстановлен")
    else:
        print(f"⚠️ {filename}: footer-grid не найден")

print("\n✅ Готово!")
