import pandas as pd
import requests
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LinearRegression

# -----------------------------
# WEATHER FUNCTION
# -----------------------------
def get_weather(city):
    try:
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url, timeout=5)
        data = response.json()

        current = data['current_condition'][0]

        temp = int(current['temp_C'])
        humidity = int(current['humidity'])

        # Rainfall handling (more realistic)
        rainfall = float(current.get('precipMM', 0))

        # Improve realism:
        # If rainfall is 0, check weather description
        weather_desc = current['weatherDesc'][0]['value'].lower()

        if rainfall == 0:
            if "rain" in weather_desc:
                rainfall = 2.5   # light rain estimate
            else:
                rainfall = 0.0   # no rain

        return temp, humidity, rainfall

    except:
        return 30, 70, 5


# -----------------------------
# CROP MODEL
# -----------------------------
def train_crop_model():
    data = pd.DataFrame({
        'temp': [25, 30, 35, 28, 32],
        'humidity': [60, 70, 80, 65, 75],
        'rainfall': [10, 20, 5, 15, 25],
        'crop': ['Wheat', 'Rice', 'Millet', 'Maize', 'Rice']
    })

    X = data[['temp', 'humidity', 'rainfall']]
    y = data['crop']

    model = RandomForestClassifier()
    model.fit(X, y)
    return model

# -----------------------------
# PRICE MODEL
# -----------------------------
def train_price_model():
    data = pd.read_csv("crop_price.csv")

    X = data[['rainfall', 'demand']]
    y = data['price']

    model = LinearRegression()
    model.fit(X, y)
    return model

# -----------------------------
# MAIN SYSTEM
# -----------------------------
def smart_agriculture():
    city = input("Enter your City/District: ")

    temp, humidity, rainfall = get_weather(city)

    crop_model = train_crop_model()
    price_model = train_price_model()

    # FIX warning using DataFrame
    input_data = pd.DataFrame([[temp, humidity, rainfall]],
                              columns=['temp', 'humidity', 'rainfall'])

    crop = crop_model.predict(input_data)[0]

    demand = 70
    price_input = pd.DataFrame([[rainfall, demand]],
                               columns=['rainfall', 'demand'])

    price = price_model.predict(price_input)[0]

    # -----------------------------
    # NEW FEATURES
    # -----------------------------

    # 1. Profit Calculation
    cost_per_kg = 15
    profit = price - cost_per_kg

    # 2. Top Crop Options (static for demo)
    crop_options = [
        ("Rice", round(price,2)),
        ("Maize", round(price-5,2)),
        ("Wheat", round(price-10,2))
    ]

    # 3. Rain Alert
    if rainfall > 20:
        weather_alert = "Heavy rainfall expected. Avoid irrigation"
    else:
        weather_alert = "Normal weather conditions"

    # 4. Pest Solution
    if humidity > 75:
        pest_solution = "Use neem oil or organic pesticide"
    else:
        pest_solution = "No major pest threat"

    # 5. Water Requirement
    water_liters = 8 if temp > 30 else 5

    # 6. Sowing & Harvest
    sowing = "Next 10-15 days"
    harvest = "3-4 months"

    # 7. Overall Risk
    if rainfall > 25 or humidity > 80:
        risk = "High Risk"
    else:
        risk = "Low Risk"

    # 8. Market Trend
    trend = "Increasing" if price > 30 else "Stable"

    # -----------------------------
    # OUTPUT
    # -----------------------------
    print("\n----------------------------------------")
    print("SMART AGRICULTURE AI SYSTEM REPORT")
    print("----------------------------------------")

    print(f"Location           : {city.capitalize()}")
    print(f"Temperature        : {temp} °C")
    print(f"Humidity           : {humidity} %")
    print(f"Rainfall           : {rainfall} mm")

    print("\nCROP RECOMMENDATION")
    print(f"Suggested Crop     : {crop}")

    print("\nTop Crop Options:")
    for i, (c, p) in enumerate(crop_options, 1):
        print(f"{i}. {c} - Rs. {p}/kg")

    print("\nFARMING GUIDANCE")
    print(f"Water Required     : {water_liters} liters/plant/day")

    if humidity > 70:
        irrigation = "Drip Irrigation"
    else:
        irrigation = "Sprinkler Irrigation"

    print(f"Irrigation Method  : {irrigation}")
    print("Fertilizer Advice  : Nitrogen-based fertilizer")

    if humidity > 75:
        pest = "High Risk"
    else:
        pest = "Low Risk"

    print(f"Pest Risk Level    : {pest}")
    print(f"Pest Control       : {pest_solution}")

    print("\nWeather Advisory   :", weather_alert)
    print(f"Sowing Period      : {sowing}")
    print(f"Harvest Time       : {harvest}")

    print("\nMARKET ANALYSIS")
    print(f"Predicted Price    : Rs. {round(price,2)} per kg")
    print(f"Estimated Cost     : Rs. {cost_per_kg} per kg")
    print(f"Expected Profit    : Rs. {round(profit,2)} per kg")
    print(f"Market Trend       : {trend}")

    print(f"\nOverall Risk       : {risk}")

    print("----------------------------------------")

# -----------------------------
# RUN
# -----------------------------
smart_agriculture()
