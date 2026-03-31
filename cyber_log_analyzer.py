import re
import pandas as pd

log_pattern = r'(\d+\.\d+\.\d+\.\d+).*\[(.*?)\].*"(.*?)"'

data = []

with open("sample.log", "r") as file:
    for line in file:
        match = re.search(log_pattern, line)
        if match:
            ip = match.group(1)
            time = match.group(2)
            action = match.group(3)

            data.append([ip, time, action])

df = pd.DataFrame(data, columns=["IP","Time","Action"])

failed = df[df["Action"]=="LOGIN FAILED"]

attempts = failed.groupby("IP").size()

suspicious = attempts[attempts > 3]

print("Suspicious IPs:")
print(suspicious)

df.to_csv("output.csv", index=False)

top_ips = df["IP"].value_counts()

print("\nTop IPs:")
print(top_ips.head(10))

import matplotlib.pyplot as plt

top_ips.plot(kind="bar")

plt.title("Top IP Activity")
plt.xlabel("IP Address")
plt.ylabel("Requests")
plt.show()