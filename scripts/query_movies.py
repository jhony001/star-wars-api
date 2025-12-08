import json
import urllib.request

q = '{ movies { id title opening_crawl director producers release_date } }'
req = urllib.request.Request('http://127.0.0.1:8000/graphql/', data=json.dumps({'query': q}).encode(), headers={'Content-Type': 'application/json'})
try:
    resp = urllib.request.urlopen(req, timeout=10)
    print(resp.read().decode())
except Exception as e:
    print('ERROR', e)
