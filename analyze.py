import json
import statistics
from requests_ratelimiter import LimiterSession

session = LimiterSession(per_second=1)
preamble = '''
This list was created by compiling every English ranked quote completed by players in the top 1000 globally.
PP was calculated using the median of PP earned.

'''

def save(name, data):
    with open(f'{name}.txt', 'w', encoding='utf-8') as f:
        f.write(data)

def save_json(name, data):
    with open(f'data/{name}.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_json(name):
    with open(f'data/{name}.json', 'r', encoding='utf-8') as f:
        return json.load(f)

quotes = load_json('quotes')
users = load_json('users')
user_quotes = load_json('user_quotes')
user_rank = load_json('user_rank')

def read_easiest_quotes(min_users = 1, limit = 100):
    data = {}

    for userId in user_rank:
        user_quote = user_quotes[userId]
        
        i = 1
        for quote in user_quote:
            quoteId = quote['bestRace']['quoteId']
            pp = quote['bestRace']['pp']

            if not quoteId in data:
                data[quoteId] = []
            data[quoteId].append(pp)
            i += 1

    data1 = []
    for quoteId in data:
        values = data[quoteId]
        words = len(quotes[quoteId]['text'].split()) - 1

        if len(values) < min_users:
            continue

        value = statistics.median(values)
        data1.append({'id': quoteId, 'v': value, 'n': len(values), 'w':words})

    best = sorted(data1, key=lambda x: x['v'], reverse=False)
    best = best[-limit:]
    best.reverse()
    return best

def read_corpus():
    data = []

    for userId in user_rank:
        user_quote = user_quotes[userId]
        
        for quote in user_quote:
            quoteId = quote['bestRace']['quoteId']
            text = quotes[quoteId]['text']

            if not text in data:
                data.append(text)

    output = ''
    for text in data:
        output += f'{text}\n\n'
    return output


def print_easiest_quotes(data):
    i = 1
    output = ''
    for item in data:
        quoteId = item['id']
        value = item['v']
        words = item['w']
        n = item['n']
        quote = quotes[quoteId]
        output += f'#{i} | {quoteId} | {round(value)} pp | {n} users | {words} words | {quote['source']['title']}\n'
        i += 1

    return output


easiest_quotes = print_easiest_quotes(read_easiest_quotes(25, 500))
save('typegg-top500', preamble + easiest_quotes)

easiest_quotes = print_easiest_quotes(read_easiest_quotes(10, 500))
save('typegg-top500-l1', preamble + easiest_quotes)

easiest_quotes = print_easiest_quotes(read_easiest_quotes(5, 500))
save('typegg-top500-l2', preamble + easiest_quotes)

easiest_quotes = print_easiest_quotes(read_easiest_quotes(1, 500))
save('typegg-top500-l3', preamble + easiest_quotes)

#save('typegg', read_corpus())
