from faker import Faker
import pandas as pd
import random

fake = Faker("en_IN")

data = []

for i in range(1000):
    data.append({
        "CustomerID": i + 1,
        "FirstName": fake.first_name(),
        "LastName": fake.last_name(),
        "Email": fake.email(),
        "Phone": fake.phone_number(),
        "Age": random.randint(18, 70),
        "Gender": random.choice(["Male", "Female"]),
        "Address": fake.address().replace("\n", ", "),
        "City": fake.city(),
        "State": fake.state(),
        "Pincode": fake.postcode(),
        "Occupation": fake.job(),
        "Company": fake.company(),
        "Salary": random.randint(250000, 1800000),
        "CreditScore": random.randint(300, 900),
        "LoanAmount": random.randint(10000, 1000000),
        "LoanStatus": random.choice(["Approved", "Rejected"]),
        "RiskLevel": random.choice(["Low", "Medium", "High"])
    })

df = pd.DataFrame(data)

df.to_excel("Fake_Customers.xlsx", index=False)

print("Excel file created successfully!")