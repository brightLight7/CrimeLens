import requests

url = "https://data.police.uk/api/crimes-street/all-crime"

response = requests.get(url, params={"lat": "51.5074", "lng": "-0.1278", "date": "2026-09"})

print(response.status_code)
#print(response.text)
data = response.json()
typeOfData = type(data)
# print(typeOfData)
# print(len(data))
# print(data[0])
# print(type(data[0]))
# print(data[0].keys())

# print(data[0]["category"])
# print(data[0]["location"]["latitude"])
# print(data[0]["location"]["street"]["name"])
# print(data[0]["outcome_status"])

transformed_records = []
rejected_records = []

for crime in data:
    try:
        transformed_crime = {
            "id": crime["id"],
            "category": crime["category"],
            "month": crime["month"],
            "latitude": float(crime["location"]["latitude"]),
            "longitude": float(crime["location"]["longitude"]),
            "street_name": crime["location"]["street"]["name"],
            "outcome_status":crime["outcome_status"]
        }
        transformed_records.append(transformed_crime)
    except ValueError:
       rejected_records.append(crime) 
    except KeyError:
        rejected_records.append(crime)
    except TypeError:
        rejected_records.append(crime)

    

print(transformed_records[0])
print(len(transformed_records))

print("Extracted records: ", len(data))
print("Transformed records: "+str(len(transformed_records)))
print("Rejected records:",len(rejected_records))