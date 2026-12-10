import http.client
import secrets_file
import json

apiKeyEmail = secrets_file.API_KEY_EMAIL
apiKeyKey = secrets_file.API_KEY_KEY
conn = http.client.HTTPSConnection("api.cloudflare.com")


headers = {
    'Content-Type': "application/json",
    'X-Auth-Email': apiKeyEmail,
    "Authorization": f"Bearer {apiKeyKey}"
    }

# Get Zone Name and ID
conn.request("GET", "/client/v4/zones?page=1&per_page=1000", headers=headers)
res = conn.getresponse()
data = res.read().decode("utf-8")
zoneData = json.loads(data)


zoneData = json.loads(data)

print("HTTP Status:", res.status)
print(json.dumps(zoneData, indent=4))




for i in range (0, len (zoneData['result'])):
    zoneID = zoneData['result'][i]['id']
    zoneName = zoneData['result'][i]['name']
    print(zoneID +", "+zoneName)
