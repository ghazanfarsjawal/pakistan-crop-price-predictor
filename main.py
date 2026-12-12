# Pakistan Crop Price Predictor
# Simple prototype - predicts next month price from past prices

# Past 6 months prices for Wheat (per 40kg) in Punjab
wheat_prices = [2800, 2950, 3100, 3050, 3250, 3400]

# Past 6 months prices for Onion (per 40kg)
onion_prices = [1800, 2100, 2600, 2400, 2900, 3200]

def predict_next_price(prices):
    # Simple prediction: average of last 3 months + small increase
    last_3_avg = sum(prices[-3:]) / 3
    predicted = last_3_avg * 1.05
    return round(predicted)

print("Pakistan Crop Price Predictor")
print("-----------------------------")
print(f"Wheat next month predicted price: {predict_next_price(wheat_prices)} Rs / 40kg")
print(f"Onion next month predicted price: {predict_next_price(onion_prices)} Rs / 40kg")
print("\nNote: This is a simple prototype. Real version will use weather + market data.")
