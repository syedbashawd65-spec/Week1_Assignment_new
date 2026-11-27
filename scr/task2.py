import csv
import json
import os
import requests
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("API_KEY")
print(f"API Key Loaded: {api_key}")


employees = []
high_earners = []

with open("employee.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    fieldnames = reader.fieldnames

    for row in reader:
        try:
            row["salary"] = int(row["salary"])
        except ValueError:
            row["salary"] = 0

        employees.append(row)

        if row["salary"] > 50000:
            high_earners.append(row)


with open("employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)


with open("high_earners.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames,
        extrasaction="ignore"
    )

    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")


try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=5
    )

    response.raise_for_status()

    users = response.json()

    for user in users[:3]:
        print(
            f"{user['id']} - "
            f"{user['name']} - "
            f"{user['email']}"
        )

    user_data = []

    for user in users:
        user_data.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        })

    with open("users.json", "w", encoding="utf-8") as file:
        json.dump(user_data, file, indent=4)

except requests.exceptions.Timeout:
    print("Timeout occurred!")

except requests.exceptions.ConnectionError:
    print("Connection error occurred!")

except Exception as e:
    print("Error:", e)


try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not Found")

except requests.exceptions.ConnectionError:
    print("Connection Error")

except requests.exceptions.Timeout:
    print("Timeout while checking user 9999")