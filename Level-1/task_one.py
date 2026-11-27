
"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []


def add_to_basket(item: dict) -> list:
    '''Adds an item to the basket'''
    basket.append(item)
    return basket


def validate_basket_input(user_basket: list) -> str:
    '''Checks the validation of the basket given
    and returns an error message if it is not valid'''
    if len(user_basket) <= 0 or user_basket == []:
        return "Basket is empty"
    return "Valid"


def get_receipt_price_text(price: float) -> str:
    '''Gets the price of an item to display on the receipt'''
    if price == 0:
        return "Free"
    return f"£{price:.2f}"


def generate_receipt(user_basket: list) -> str:
    '''Generates the receipt for the user's basket'''
    basket_validation_check = validate_basket_input(user_basket)
    if not basket_validation_check == "Valid":
        return basket_validation_check

    receipt_text = ""
    total_price = 0
    for item in user_basket:
        receipt_text += item["name"] + " - " + \
            get_receipt_price_text(item["price"]) + "\n"
        total_price += item["price"]
    total_price = f"£{total_price:.2f}"
    receipt_text += "Total: " + total_price
    return receipt_text  # return the receipt string


if __name__ == "__main__":
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Milk",
        "price": 0.80
    })
    add_to_basket({
        "name": "Butter",
        "price": 1.20
    })
    print(generate_receipt(basket))
