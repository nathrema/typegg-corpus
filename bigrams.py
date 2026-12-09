alpha = "abcdefghijklmnopqrstuvwxyz"
alpha_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numeric = "0123456789"
punc = "\"',.-;"

def load(name):
    with open(f'{name}.txt', 'r', encoding='utf-8') as f:
        return f.read()

def percent(value, total):
    return round((value / total) * 100, 4)

def is_str(value, charset):
    for char in value:
        if not char in charset:
            return False
    return True

def is_lower(value):
    return is_str(value, alpha)

def is_upper(value):
    return is_str(value, alpha_upper)

def is_numeric(value):
    return is_str(value, numeric)

def is_punc(value):
    return not is_lower(value) and not is_upper(value) and not is_numeric(value)

corpus = load('typegg')
chars = {}
lookback = None

for char in corpus:
    if lookback is None:
        lookback = char
        continue

    gram = lookback + char

    if not gram in chars:
        chars[gram] = {'c':gram,'v':0}
    chars[gram]['v'] += 1
    lookback = char

best = sorted(chars.values(), key=lambda x: x['v'], reverse=True)

total = len(corpus)

counts = {'A':0,'!':0,'a':0,'0':0}
for value in best:
    char = value['c']
    count = value['v']

    if is_numeric(char):
        print(f'{char}: {count} {percent(count, total)}%')

    if is_punc(value):
        counts['!'] += count
    if is_upper(value):
        counts['A'] += count
    if is_lower(value):
        counts['a'] += count
    if is_numeric(value):
        counts['0'] += count

print(f'\na: {counts['a']} {percent(counts["a"], total)}%')
print(f'A: {counts['A']} {percent(counts["A"], total)}%')
print(f'!: {counts['!']} {percent(counts["!"], total)}%')
print(f'0: {counts['0']} {percent(counts["0"], total)}%')
