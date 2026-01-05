import json
import matplotlib.pyplot as plt

# Load JSON
with open("C:\\Users\\HP ZBOOK\\Desktop\\EEG\\mne-python.json", "r") as f:
    data = json.load(f)
x = data.get("x", [])
y = data.get("y", [])

plt.figure()
plt.plot(x, y)
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Graph from JSON")
plt.show()
