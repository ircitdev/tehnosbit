import os
import re

files_to_update = ['about.html', 'catalog.html', 'dostavka.html', 'garantiya.html', 'kontakty.html', 'otzyvy.html']

for filename in files_to_update:
    if not os.path.exists(filename):
        continue
        
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Ищем footer-bottom без ИП Гуляев
    pattern1 = re.compile(r'(<div class="footer-bottom">[\s\S]*?<p>&copy; 2007–2025[^<]*</p>)(\s*</div>)', re.DOTALL)
    match = pattern1.search(content)
    
    if match and 'ИП Гуляев' not in match.group(0):
        # Добавляем строку с ИП
        new_content = pattern1.sub(r'\1\n                <p>ИП Гуляев Алексей Геннадьевич | ИНН: 344806069023</p>\2', content)
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"✅ {filename}: Добавлены реквизиты ИП")
    elif 'ИП Гуляев' in content:
        print(f"✓ {filename}: Реквизиты ИП уже есть")
    else:
        print(f"⚠️ {filename}: Не найден блок для обновления")
        
