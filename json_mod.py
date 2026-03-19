import json

x = '{"anu":89,"koi":90}'
print(x)

y = json.loads(x)
print(y["anu"])

k = json.dumps(x)
print(k)