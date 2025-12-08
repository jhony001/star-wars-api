import urllib.parse
import urllib.request

q = '{ characters { id name homeworld { id name } movies { id title } } }'
url = 'http://127.0.0.1:8000/graphql/?' + urllib.parse.urlencode({'query': q})
try:
    resp = urllib.request.urlopen(url, timeout=10)
    print(resp.read().decode())
except Exception as e:
    print('ERROR', e)
