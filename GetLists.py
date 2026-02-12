import secrets_file
import json
from cloudflare import Cloudflare

apiKeyEmail = secrets_file.API_KEY_EMAIL
accountId = secrets_file.ACCOUNT_ID
apiToken = secrets_file.API_KEY_KEY

#conn = http.client.HTTPSConnection("api.cloudflare.com")

client = Cloudflare(api_token=apiToken,)
page = client.rules.lists.list(account_id=accountId,)
        
print(json.dumps(page, indent=4))
