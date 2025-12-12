import os

files_to_fix = [
    'catalog.html',
    'dostavka.html', 
    'garantiya.html',
    'otzyvy.html',
    'about.html',
    'kontakty.html'
]

# Новый правильный footer с обновлённой структурой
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
                    <h4>Навигация</h4>
                    <ul>
                        <li><a href="catalog.html">Каталог</a></li>
                        <li><a href="techno-select.html">TechnoSelect</a></li>
                        <li><a href="dostavka.html">Доставка</a></li>
                        <li><a href="garantiya.html">Гарантия</a></li>
                        <li><a href="skupka.html">Скупка техники</a></li>
                    </ul>
                </div>

                <div class="footer-nav">
                    <h4>Информация</h4>
                    <ul>
                        <li><a href="privacy-policy.html">Политика конфиденциальности</a></li>
                        <li><a href="terms-of-use.html">Пользовательское соглашение</a></li>
                        <li><a href="public-offer.html">Договор публичной оферты</a></li>
                        <li><a href="cookie-policy.html">Политика Cookie</a></li>
                        <li><a href="return-policy.html">Правила возврата и обмена</a></li>
                        <li><a href="consent.html">Согласие на обработку ПД</a></li>
                        <li><a href="promo-rules.html">Правила проведения акций</a></li>
                        <li><a href="seller-info.html">Информация о продавце</a></li>
                        <li><a href="data-processing.html">Положение по обработке ПД</a></li>
                    </ul>
                </div>

                <div class="footer-contacts">
                    <h4>Контакты</h4>
                    
                    <p class="footer-phone">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>
                        </svg>
                        <a href="tel:+79608889944">+7 960 888 99 44</a>
                    </p>
                    
                    <p class="footer-email">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/>
                            <polyline points="22,6 12,13 2,6"/>
                        </svg>
                        <a href="mailto:tsbt@yandex.ru">tsbt@yandex.ru</a>
                    </p>
                    
                    <div class="footer-store">
                        <p><strong>Магазин на Энгельса:</strong></p>
                        <p class="footer-address">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
                                <circle cx="12" cy="10" r="3"/>
                            </svg>
                            ул. Энгельса, 15, Михайловка, 403343
                        </p>
                        <p class="footer-hours">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <circle cx="12" cy="12" r="10"/>
                                <polyline points="12 6 12 12 16 14"/>
                            </svg>
                            Пн-Сб: 9:00 – 19:00
                        </p>
                    </div>
                    
                    <div class="footer-store">
                        <p><strong>Магазин на Торговой:</strong></p>
                        <p class="footer-address">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
                                <circle cx="12" cy="10" r="3"/>
                            </svg>
                            ул. Торговая, 59, Михайловка, 403348
                        </p>
                        <p class="footer-hours">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <circle cx="12" cy="12" r="10"/>
                                <polyline points="12 6 12 12 16 14"/>
                            </svg>
                            Пн-Сб: 9:00 – 18:00
                        </p>
                    </div>
                    
                    <a href="https://t.me/tehnosbyt" target="_blank" class="btn btn-primary btn-sm" style="margin-top: 1rem;">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                            <path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/>
                        </svg>
                        Telegram
                    </a>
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
    
    print(f"✅ {filename}: footer обновлён")

print("\n✅ Все footer'ы обновлены с новой структурой!")
