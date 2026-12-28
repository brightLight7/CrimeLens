import requests

url = "https://data.police.uk/api/crimes-street/all-crime"

response = requests.get(url, params={"lat": "51.5074", "lng": "-0.1278", "date": "2026-09"})

print(response.status_code)
#print(response.text)
data = response.json()
typeOfData = type(data)
print(typeOfData)
print(len(data))
print(data[0])
print(type(data[0]))
print(data[0].keys())

print(data[0]["category"])
print(data[0]["location"]["latitude"])
print(data[0]["location"]["street"]["name"])
print(data[0]["outcome_status"])

for crime in data:
    print(crime["category"])
    print(crime["location"]["latitude"])
    print(crime["location"]["street"]["name"])
    print(crime["outcome_status"])
