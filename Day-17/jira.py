import requests
from requests.auth import HTTPBasicAuth
import json
from flask import Flask

app = Flask(__name__)

@app.route('/createJIRA', methods=['POST'])
def createJIRA():
  url = "https://ritusevta.atlassian.net/rest/api/3/issue"

  API_TOKEN= os.getenv("apitoken")

  auth = HTTPBasicAuth("ritusevta@gmail.com", API_TOKEN)

  headers = {
   "Accept": "application/json",
   "Content-Type": "application/json"
}

payload = json.dumps( {
  "fields": {
    "description": {
      "content": [
        {
          "content": [
            {
              "text": "Creating an issue via REST API",
              "type": "text"
            }
          ],
          "type": "paragraph"
        }
      ],
      "type": "doc",
      "version": 1
    },
    "issuetype": {
      "id": "10040"
    },
    "project": {
      "key": "ritusevta"
    },
    "summary": "jira issue created via rest api",
  },
  "update": {}
} )

response = requests.request(
   "POST",
   url,
   data=payload,
   headers=headers,
   auth=auth
)

return json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": "))

app.run('0.0.0.0',port=5000)
