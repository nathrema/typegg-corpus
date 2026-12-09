import json
from requests_ratelimiter import LimiterSession

session = LimiterSession(per_second=1)

def save_json(name, data):
    with open(f'data/{name}.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_json(name):
    try:
        with open(f'data/{name}.json', 'r', encoding='utf-8') as f:
            return json.load(f, ensure_ascii=False, indent=4)
    except:
        return json.loads('{}')

def get_users(page = 0):
    response = session.get(f'https://api.typegg.io/v1/leaders?perPage=1000&gamemode=solo&page={page}')
    return json.loads(response.content)

def get_quotes(user):
    response = session.get(f'https://api.typegg.io/v1/users/{user}/quotes?perPage=1000&gamemode=solo&sort=pp&universe=en&status=ranked')
    return json.loads(response.content)


quotes = json.loads('{}')
user_quotes = json.loads('{}')
user_rank = json.loads('[]')

users = get_users()
save_json('users', users['users']);

i = 0
for item1 in users['users']:
    user = item1['userId']
    layout = item1['hardware']['layoutFamily']
    keyboard = item1['hardware']['keyboard']
    i += 1

#    if layout.lower() == "qwerty" or len(layout) == 0:
#        continue
    print(f'#{i} {user} {layout} {keyboard}')

    user_rank.append(user)
    user_quote = get_quotes(user)
    user_quotes[user] = []

    for item in user_quote['quotes']:
        quote = item['quote']
        del item['quote']

        if not quote['quoteId'] in quotes:
            quotes[quote['quoteId']] = quote

        user_quotes[user].append(item)

save_json('user_rank', user_rank)
save_json('user_quotes', user_quotes)
save_json('quotes', quotes)

