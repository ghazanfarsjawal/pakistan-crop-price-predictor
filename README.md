# Pakistan Crop Price Predictor

## Summary
This project helps farmers in Pakistan predict crop prices using AI. It uses past prices, weather and season data to give a simple price prediction so farmers can decide when to sell their crops for better profit.


## Problem In Pakistan, farmers do not know what will be the price of their crop like wheat, cotton and mango next month. Sometimes they sell too cheap and face loss.

## Solution
I will build a machine learning model to predict crop price in Pakistan.

## Features (Inputs)
- Crop name (Wheat, Cotton, Mango, Rice)
- City (Lahore, Multan, Karachi, Hyderabad)
- Month and Season
- Rainfall in mm
- Diesel price and Fertilizer price

## Output
Price per 40 kg in PKR

## Method
1. Collect training data of last 5 years crop prices from markets.
2. Use Linear Regression to learn coefficients with least squares method.
3. Split data into training data and test data to avoid overfitting.
4. Check predictions on test data.
5. Later, add farmer reviews using Bag of Words and TF-IDF, and try a Neural Network.

## Why this is AI?
It learns from past prices and weather data to predict new prices, instead of using fixed rules.

## Future Work
- Add nearest neighbor method for similar cities
- Add a mobile app where farmer enters crop and city and gets price
## Course Project
This project was created as part of the Building AI course by Elements of AI.
