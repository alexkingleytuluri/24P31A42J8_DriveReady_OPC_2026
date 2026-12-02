
from tools import search_faq, get_price, is_open

print("\n--- FAQ TEST ---")
print(search_faq.invoke({
    "question": "Do you provide eggless cakes?"
}))

print("\n--- PRICE TEST ---")
print(get_price.invoke({
    "item": "chocolate cake",
    "qty": 2
}))

print("\n--- OPENING HOURS TEST ---")
print(is_open.invoke({
    "day": "Sunday"
}))
