from rag_engine import answer_policy
from price_model import train_model, predict_price

# Train model once
model, columns = train_model()

print("AI Assistant")
print("You can:")
print("- Type 'predict' to predict house price")
print("- Ask a tax/policy question")
print("- Type 'q' to quit")

while True:
    print("\n---------------------")
    user_input = input("Ask a question (q to quit): ").strip().lower()

    if user_input == "q":
        break

    # -------------------------
    # PRICE PREDICTION MODE
    # -------------------------
    if "predict" in user_input or "price" in user_input:
        try:
            house_age = float(input("House age (years): "))
            distance = float(input("Distance to city center (km): "))
            rooms = int(input("Number of rooms: "))
            bathrooms = int(input("Number of bathrooms: "))
            area = float(input("Area (sqm): "))

            user_data = {
                "house_age": house_age,
                "distance_to_city_center": distance,
                "rooms": rooms,
                "bathrooms": bathrooms,
                "area_sqm": area
            }

            price = predict_price(model, columns, user_data)

            print("\n Predicted House Price:", round(price, 2))

        except ValueError:
            print("Invalid input. Please enter numbers only.")

    # -------------------------
    # TAX / POLICY MODE (RAG)
    # -------------------------
    else:
        answer = answer_policy(user_input)
        print("\nAnswer:\n", answer)
