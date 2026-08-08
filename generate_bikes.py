import json

bikes = [

    {
        "name": "Hero Splendor Plus",
        "price": 80000,
        "engine": "97cc",
        "mileage": 65,
        "type": "commuter",
        "experience": "beginner",
        "usage": "daily",
        "reason": "Best choice for affordable daily commuting."
    },

    {
        "name": "Honda Shine",
        "price": 90000,
        "engine": "125cc",
        "mileage": 60,
        "type": "commuter",
        "experience": "beginner",
        "usage": "daily",
        "reason": "Reliable commuter with excellent mileage."
    },

    {
        "name": "TVS Raider 125",
        "price": 100000,
        "engine": "124cc",
        "mileage": 56,
        "type": "commuter",
        "experience": "beginner",
        "usage": "city",
        "reason": "Sporty commuter perfect for city rides."
    },

    {
        "name": "Bajaj Pulsar 125",
        "price": 105000,
        "engine": "125cc",
        "mileage": 55,
        "type": "commuter",
        "experience": "beginner",
        "usage": "daily",
        "reason": "Affordable bike with sporty styling."
    },

    {
        "name": "Honda Unicorn",
        "price": 120000,
        "engine": "162cc",
        "mileage": 50,
        "type": "commuter",
        "experience": "intermediate",
        "usage": "daily",
        "reason": "Smooth engine and excellent reliability."
    },

    {
        "name": "Hero Xtreme 160R",
        "price": 130000,
        "engine": "163cc",
        "mileage": 48,
        "type": "sports",
        "experience": "beginner",
        "usage": "city",
        "reason": "Ideal for young riders wanting sporty performance."
    },

    {
        "name": "Yamaha FZ-X",
        "price": 140000,
        "engine": "149cc",
        "mileage": 48,
        "type": "sports",
        "experience": "beginner",
        "usage": "city",
        "reason": "Retro styling with comfortable riding."
    },

    {
        "name": "TVS Apache RTR 160",
        "price": 145000,
        "engine": "160cc",
        "mileage": 45,
        "type": "sports",
        "experience": "beginner",
        "usage": "daily",
        "reason": "Excellent value for money."
    },

    {
        "name": "TVS Apache RTR 200 4V",
        "price": 155000,
        "engine": "197cc",
        "mileage": 40,
        "type": "sports",
        "experience": "intermediate",
        "usage": "daily",
        "reason": "Balanced performance and practicality."
    },

    {
        "name": "Yamaha MT-15 V2",
        "price": 170000,
        "engine": "155cc",
        "mileage": 48,
        "type": "sports",
        "experience": "intermediate",
        "usage": "daily",
        "reason": "Lightweight naked bike with excellent handling."
    },

    {
        "name": "Yamaha R15 V4",
        "price": 190000,
        "engine": "155cc",
        "mileage": 45,
        "type": "sports",
        "experience": "advanced",
        "usage": "city",
        "reason": "Track-inspired sports bike."
    },

    {
        "name": "KTM Duke 200",
        "price": 205000,
        "engine": "199cc",
        "mileage": 35,
        "type": "sports",
        "experience": "advanced",
        "usage": "daily",
        "reason": "Sharp handling and powerful engine."
    },

    {
        "name": "KTM RC 200",
        "price": 220000,
        "engine": "199cc",
        "mileage": 34,
        "type": "sports",
        "experience": "advanced",
        "usage": "city",
        "reason": "Perfect for enthusiasts seeking performance."
    },

    {
        "name": "Bajaj Pulsar NS200",
        "price": 180000,
        "engine": "199cc",
        "mileage": 38,
        "type": "sports",
        "experience": "intermediate",
        "usage": "daily",
        "reason": "Powerful street bike with aggressive styling."
    },

    {
        "name": "Royal Enfield Hunter 350",
        "price": 170000,
        "engine": "349cc",
        "mileage": 36,
        "type": "cruiser",
        "experience": "beginner",
        "usage": "city",
        "reason": "Comfortable and stylish city cruiser."
    },

    {
        "name": "Honda CB350",
        "price": 210000,
        "engine": "348cc",
        "mileage": 35,
        "type": "cruiser",
        "experience": "intermediate",
        "usage": "touring",
        "reason": "Reliable for long-distance touring."
    },

    {
        "name": "Royal Enfield Classic 350",
        "price": 225000,
        "engine": "349cc",
        "mileage": 35,
        "type": "cruiser",
        "experience": "intermediate",
        "usage": "city",
        "reason": "Classic styling with relaxed riding."
    },

    {
        "name": "Royal Enfield Meteor 350",
        "price": 240000,
        "engine": "349cc",
        "mileage": 34,
        "type": "cruiser",
        "experience": "advanced",
        "usage": "touring",
        "reason": "Made for comfortable highway cruising."
    },

    {
        "name": "Harley Davidson X440",
        "price": 280000,
        "engine": "440cc",
        "mileage": 33,
        "type": "cruiser",
        "experience": "advanced",
        "usage": "touring",
        "reason": "Premium cruiser with strong road presence."
    },

    {
        "name": "Suzuki V-Strom SX",
        "price": 215000,
        "engine": "249cc",
        "mileage": 36,
        "type": "adventure",
        "experience": "intermediate",
        "usage": "touring",
        "reason": "Comfortable adventure tourer."
    },

    {
        "name": "KTM Adventure 250",
        "price": 250000,
        "engine": "248cc",
        "mileage": 34,
        "type": "adventure",
        "experience": "advanced",
        "usage": "touring",
        "reason": "Excellent for weekend adventures."
    },

    {
        "name": "Royal Enfield Himalayan 450",
        "price": 290000,
        "engine": "452cc",
        "mileage": 30,
        "type": "adventure",
        "experience": "advanced",
        "usage": "touring",
        "reason": "Built for serious adventure touring."
    },

    {
        "name": "BMW G310GS",
        "price": 330000,
        "engine": "313cc",
        "mileage": 30,
        "type": "adventure",
        "experience": "advanced",
        "usage": "touring",
        "reason": "Premium lightweight adventure motorcycle."
    },

    {
        "name": "KTM Adventure 390",
        "price": 360000,
        "engine": "373cc",
        "mileage": 28,
        "type": "adventure",
        "experience": "advanced",
        "usage": "touring",
        "reason": "One of the best adventure bikes in its segment."
    },

    {
        "name": "BMW G310R",
        "price": 310000,
        "engine": "313cc",
        "mileage": 31,
        "type": "sports",
        "experience": "advanced",
        "usage": "city",
        "reason": "Premium naked sports motorcycle."
    },

    {
        "name": "TVS Apache RR310",
        "price": 305000,
        "engine": "312cc",
        "mileage": 30,
        "type": "sports",
        "experience": "advanced",
        "usage": "daily",
        "reason": "Fully faired sports bike with advanced features."
    },

    {
        "name": "Bajaj Dominar 400",
        "price": 260000,
        "engine": "373cc",
        "mileage": 30,
        "type": "tourer",
        "experience": "advanced",
        "usage": "touring",
        "reason": "Excellent highway touring motorcycle."
    }

]

with open("bikes.json", "w") as file:
    json.dump(bikes, file, indent=4)

print("=================================")
print("bikes.json Generated Successfully!")
print("Total Bikes:", len(bikes))
print("=================================")