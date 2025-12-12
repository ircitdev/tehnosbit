#!/bin/bash
echo "=== 📞 ПРОВЕРКА ТЕЛЕФОНОВ ==="
echo "Телефон +7 960 888 99 44:"
grep -l "+7 960 888 99 44" *.html | wc -l
echo "файлов"
echo

echo "=== 🏠 ПРОВЕРКА АДРЕСОВ ==="
echo "Адрес Энгельса, 15:"
grep -l "Энгельса, 15" *.html | wc -l
echo "файлов"
echo "Адрес Торговая, 59:"
grep -l "Торговая, 59" *.html | wc -l
echo "файлов"
echo

echo "=== 📄 ПРОВЕРКА РЕКВИЗИТОВ ==="
echo "ИП Гуляев Алексей Геннадьевич:"
grep -l "ИП Гуляев" *.html | wc -l
echo "файлов"
echo "ИНН: 344806069023:"
grep -l "344806069023" *.html | wc -l
echo "файлов"
echo

echo "=== 📧 ПРОВЕРКА EMAIL ==="
echo "Email tsbt@yandex.ru:"
grep -l "tsbt@yandex.ru" *.html | wc -l
echo "файлов"
echo

echo "=== ⏰ ПРОВЕРКА ГРАФИКОВ РАБОТЫ ==="
echo "График 9:00 – 19:00:"
grep -l "9:00 – 19:00\|9:00 до 19:00" *.html | wc -l
echo "файлов"
echo "График 9:00 – 18:00:"
grep -l "9:00 – 18:00\|9:00 до 18:00" *.html | wc -l
echo "файлов"
echo

echo "=== ©️ ПРОВЕРКА КОПИРАЙТА ==="
echo "Год 2007–2025:"
grep -l "2007–2025" *.html | wc -l
echo "файлов"
