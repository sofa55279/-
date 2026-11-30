import re
import csv

#Задание 1
with open('task1-ru.txt', 'r', encoding='utf-8') as f:
    text = f.read()

pattern = r'\bс[а-яА-Я]*\b'
words = re.findall(pattern, text)

print(f"Найдено слов, начинающихся с буквы «с»: {len(words)}")
print("Список слов:")
for i, word in enumerate(words, 1):
    print(f"{i}. {word}")

#Задание 2
with open('task2.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

family_pattern = r'font-family:\s*([^;}\n]+)'
family_matches = re.findall(family_pattern, html_content, re.IGNORECASE)

face_pattern = r'<font[^>]+face=["\']([^"\']+)["\']'
face_matches = re.findall(face_pattern, html_content, re.IGNORECASE)

allraw = family_matches + face_matches

all_fonts = []
for font_list in allraw:
    fonts = [f.strip().strip("'\"") for f in font_list.split(',')]
    all_fonts.extend(fonts)

unique_fonts = []
for font in all_fonts:
    if font and font not in unique_fonts:
        unique_fonts.append(font)

print(f"\nНайдено уникальных шрифтов: {len(unique_fonts)}")
print("\nСписок шрифтов:")
for i, font in enumerate(unique_fonts, 1):
    print(f"  {i}. {font}")

#Задание 3
        
with open('task3.txt', 'r', encoding='utf-8') as f:
    text = f.read()

text = re.sub(r'\s+', ' ', text).strip()
tokens = text.split(' ')

def classify(token):
    if re.fullmatch(r'\d{1,3}', token):          
        return 'id'
    if '@' in token:                              
        return 'email'
    if token.startswith('http'):                  
        return 'site'
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', token): 
        return 'date'
    return 'surname'                              


normalized_data = []
bad_groups = 0
for start in range(0, len(tokens) - len(tokens) % 5, 5):
    group = tokens[start:start + 5]
    record = {'id': '', 'surname': '', 'email': '', 'date': '', 'site': ''}
    seen = set()
    for tok in group:
        t = classify(tok)
        record[t] = tok
        seen.add(t)
    normalized_data.append(
        [record['id'], record['surname'], record['email'],
         record['date'], record['site']]
    )
    
with open('task3_normalized.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['ID', 'Фамилия', 'Email', 'Дата регистрации', 'Сайт'])
    writer.writerows(normalized_data)

print('\nЗадание 3 находится в файле task3_normalized.csv')
