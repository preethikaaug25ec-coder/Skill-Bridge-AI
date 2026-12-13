from app import app
from database import fetch_one

client = app.test_client()
paths = [
    '/', '/onboarding', '/dashboard', '/opportunities', '/applications',
    '/skills', '/notifications', '/admin', '/admin/opportunities', '/admin/analytics'
]

for path in paths:
    resp = client.get(path)
    print(f'{path} -> {resp.status_code} {resp.mimetype}')

resp = client.get('/demo/data-analyst-aspirant', follow_redirects=True)
print(f'/demo/data-analyst-aspirant -> {resp.status_code} {resp.mimetype}')

resp = client.get('/dashboard')
print(f'/dashboard after demo -> {resp.status_code} {"Top Matches For You" in resp.get_data(as_text=True)}')

opp = fetch_one('SELECT id FROM opportunities ORDER BY id LIMIT 1')
if opp:
    resp = client.get(f"/opportunity/{opp['id']}")
    print(f'/opportunity/{opp["id"]} -> {resp.status_code}')

resp = client.get('/api/notifications')
print(f'/api/notifications -> {resp.status_code} {resp.get_json()}')
