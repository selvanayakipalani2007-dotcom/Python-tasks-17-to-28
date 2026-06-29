import pandas as pd

# Create a DataFrame
data = {
    "Name": ["Yamini", "Devi", "Kavi"],
    "Age": [22, 23, 21],
    "Department": ["IT", "CSE", "ECE"]
}

df = pd.DataFrame(data)

print(df)