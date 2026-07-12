import csv
import json
import requests
import urllib3
from pprint import pprint

# Suppress corporate firewall SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 1. Fetch the data
url= "https://serpapi.com/search.json?engine=google_light&q=Coffee&location=Austin,+Texas,+United+States&hl=en&gl=us"
response = requests.get(url, verify=False)
data = response.json()

pprint (data)