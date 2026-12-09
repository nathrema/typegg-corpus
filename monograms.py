def load(name):
    with open(f'{name}.txt', 'r', encoding='utf-8') as f:
        return f.read()

def percent(value, total):
    return round((value / total) * 100, 4)

corpus = load('typegg')
chars = {}
alpha = "abcdefghijklmnopqrstuvwxyz"
alpha_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numeric = "0123456789"

for char in corpus:
    if not char in chars:
        chars[char] = {'c':char,'v':0}
    chars[char]['v'] += 1

best = sorted(chars.values(), key=lambda x: x['v'], reverse=True)

total = len(corpus)

counts = {'A':0,'!':0,'a':0}
for value in best:
    char = value['c']
    count = value['v']

    is_punc = not (char in alpha or char in numeric or char in alpha_upper or char == " " or char == "\n")
    is_lower = char in alpha
    is_upper = char in alpha_upper
    is_numeric = char in numeric
    
    if is_punc:
        print(f'{char}: {count} {percent(count, total)}%')

    if is_punc:
        counts['!'] += count
    if is_upper:
        counts['A'] += count
    if is_lower:
        counts['a'] += count

print(f'\na: {counts['a']} {percent(counts["a"], total)}%')
print(f'A: {counts['A']} {percent(counts["A"], total)}%')
print(f'!: {counts['!']} {percent(counts["!"], total)}%')
