"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
"""


def validate_receipt_input(receipt: list) -> str:
    '''Checks the validation of the items given
    and returns an error message if it is not valid'''
    if receipt == """Total: £0.00""" or receipt == "" or len(receipt) <= 0:
        return "VAT RECEIPT\n\nTotal: £0.00\nVAT: £0.00\nTotal inc VAT: £0.00"
    return "Valid"


def find_price_from_line(receipt_line: str, vat_price_modifier: float, index: int) -> float:
    '''Find the price by taking it from the string line'''
    return float(receipt_line[index+1:]) * vat_price_modifier


def add_totals_to_receipt(vat_receipt: str, price_total: float, vat_total: float) -> str:
    '''Add the totals to the end of the receipt string'''
    vat_receipt += "\n\nTotal: " + f"£{price_total:.2f}"
    vat_receipt += "\nVAT: " + f"£{vat_total:.2f}"
    vat_receipt += "\nTotal inc VAT: " + f"£{vat_total + price_total:.2f}"
    return vat_receipt


def generate_invoice(receipt: str) -> str:
    '''Create an invoice by taking the receipt and applying VAT rules'''
    valid_receipt = validate_receipt_input(receipt)
    if not valid_receipt == "Valid":
        return valid_receipt

    vat_receipt = """VAT RECEIPT\n"""
    vat_price_modifier = 0.8
    vat_total = 0.0
    price_total = 0.0

    for receipt_line in receipt.splitlines():
        if receipt_line.startswith("Total"):
            break
        if not receipt_line.strip():
            break
        pound_sign_index = receipt_line.rfind("£")

        price = find_price_from_line(
            receipt_line, vat_price_modifier, pound_sign_index)
        receipt_line = receipt_line[:pound_sign_index] + f"£{price:.2f}"

        vat_total += float(receipt_line[pound_sign_index+1:]) * (0.25)
        price_total += price
        vat_receipt += "\n" + receipt_line

    vat_receipt = add_totals_to_receipt(vat_receipt, price_total, vat_total)
    return vat_receipt  # return the invoice string


if __name__ == "__main__":
    receipt_string = """Bread x 2 - £3.60
Milk x 1 - £0.80
Butter x 1 - £1.20
Total: £5.60"""
    print(generate_invoice(receipt_string))
