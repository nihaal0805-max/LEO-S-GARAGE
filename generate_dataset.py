import pandas as pd
import random

bikes = [
    ("Hero Splendor Plus", 80000, "commuter", "beginner", "daily"),
    ("Honda Shine", 90000, "commuter", "beginner", "daily"),
    ("TVS Raider 125", 100000, "commuter", "beginner", "city"),
    ("Bajaj Pulsar 125", 105000, "commuter", "beginner", "daily"),
    ("Honda Unicorn", 120000, "commuter", "intermediate", "daily"),

    ("Hero Xtreme 160R", 130000, "sports", "beginner", "city"),
    ("Yamaha FZ-X", 140000, "sports", "beginner", "city"),
    ("TVS Apache RTR 160", 145000, "sports", "beginner", "daily"),
    ("TVS Apache RTR 200 4V", 155000, "sports", "intermediate", "daily"),
    ("Yamaha MT-15 V2", 170000, "sports", "intermediate", "daily"),
    ("Yamaha R15 V4", 190000, "sports", "advanced", "city"),
    ("KTM Duke 200", 205000, "sports", "advanced", "daily"),
    ("KTM RC 200", 220000, "sports", "advanced", "city"),
    ("Bajaj Pulsar NS200", 180000, "sports", "intermediate", "daily"),

    ("Royal Enfield Hunter 350", 170000, "cruiser", "beginner", "city"),
    ("Honda CB350", 210000, "cruiser", "intermediate", "touring"),
    ("Royal Enfield Classic 350", 225000, "cruiser", "intermediate", "city"),
    ("Royal Enfield Meteor 350", 240000, "cruiser", "advanced", "touring"),
    ("Harley Davidson X440", 280000, "cruiser", "advanced", "touring"),

    ("Suzuki V-Strom SX", 215000, "adventure", "intermediate", "touring"),
    ("KTM Adventure 250", 250000, "adventure", "advanced", "touring"),
    ("Royal Enfield Himalayan 450", 290000, "adventure", "advanced", "touring"),
    ("BMW G310GS", 330000, "adventure", "advanced", "touring"),
    ("KTM Adventure 390", 360000, "adventure", "advanced", "touring"),

    ("BMW G310R", 310000, "sports", "advanced", "city"),
    ("TVS Apache RR310", 305000, "sports", "advanced", "daily"),
    ("Bajaj Dominar 400", 260000, "tourer", "advanced", "touring"),
]

rows = []

for i in range(500):
    bike = random.choice(bikes)

    name = bike[0]
    price = bike[1] + random.randint(-10000, 10000)
    bike_type = bike[2]
    experience = bike[3]
    usage = bike[4]

    rows.append({
        "Budget": max(70000, price),
        "Type": bike_type,
        "Experience": experience,
        "Usage": usage,
        "Bike": name
    })

df = pd.DataFrame(rows)

df.to_csv("bike_dataset.csv", index=False)

print("===================================")
print("AI Bike Dataset Generated Successfully!")
print("Total Records :", len(df))
print("Saved as bike_dataset.csv")
print("===================================")