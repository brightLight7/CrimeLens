import requests

url = "https://data.police.uk/api/crimes-street/all-crime"

response = requests.get(url, params={"lat": "51.5074", "lng": "-0.1278", "date": "2026-09"})

print(response.status_code)
data = response.json()
typeOfData = type(data)


transformed_records = []
rejected_records = []
# data[0]["location"]["latitude"] = "invalid"
# del data[1]["category"]
# data[2]["location"]["longitude"] = None

data[0]["location"]["latitude"] = -95
data[1]["location"]["latitude"] = 95
data[2]["location"]["longitude"] = -190
data[3]["location"]["longitude"] = 190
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
        if transformed_crime["latitude"] < -90: 
            raise ValueError("Latitude falls under the valid geographical range")
        elif transformed_crime["latitude"] > 90:
            raise ValueError("Latitude falls over the valid geographical range")

        if transformed_crime["longitude"] < -180: 
            raise ValueError("Longitude falls under the valid geographical range")
        elif transformed_crime["longitude"] > 180:
            raise ValueError("Longitude falls over the valid geographical range")
        
        transformed_records.append(transformed_crime)
    except ValueError as error:
       rejected_records.append({"error_type":"ValueError","error_msg": str(error),"record":crime}) 
    except KeyError as error:
        rejected_records.append({"error_type":"KeyError","error_msg": str(error),"record":crime})
    except TypeError as error:
        rejected_records.append({"error_type":"TypeError","error_msg": str(error),"record":crime})

    

print(transformed_records[0])
print(len(transformed_records))

print("Extracted records: ", len(data))
print("Transformed records: "+str(len(transformed_records)))
print("Rejected records:",len(rejected_records))

for rejected_record in rejected_records:
    print("Error Type is: "+rejected_record["error_type"])
    print("Error Message is: "+rejected_record["error_msg"])
    print("Error record is: "+str(rejected_record["record"]))