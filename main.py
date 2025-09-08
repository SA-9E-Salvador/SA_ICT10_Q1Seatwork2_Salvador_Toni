from pyscript import display

# ===============================
# Shop Info
# ===============================
shop_name = "Hirono Blindbox Shop"   # String
owner_name = "Toni Salvador"

# Integer
year_since = 2023

# Float (example: optional service fee)
service_fee = 0.05  # 5%

# Boolean
has_delivery = True
has_pickup = True
is_physical_store = True

# List of Blindbox Series
blindbox_series = [
    "Hirono: The Other One",
    "Hirono: Shelter",
    "Hirono: Echo",
]
special_editions = [
    "Hirono Limited Edition: Mini Backpack",
    "Hirono Collaboration: The Little Prince"
]

# Tuple for business hours
business_hours = ("10:00 AM", "7:00 PM")

# Dictionary for prices
menu = {
    "Hirono: The Other One": 799.00,
    "Hirono: Shelter": 849.00,
    "Hirono: Echo": 899.00,
    "Hirono Limited Edition: Mini Backpack": 1200.00,
    "Hirono Collaboration: The Little Prince": 2799.00
}

# ===============================
# Display Shop Info
# ===============================
display(shop_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display("Blindbox Pricelist", target="heading1")

# ===============================
# Display Blindbox Products
# ===============================
display(blindbox_series[0], target="prod1")
display(f"₱{menu['Hirono: The Other One']:.2f}", target="price1")

display(blindbox_series[1], target="prod2")
display(f"₱{menu['Hirono: Shelter']:.2f}", target="price2")

display(blindbox_series[2], target="prod3")
display(f"₱{menu['Hirono: Echo']:.2f}", target="price3")

display(special_editions[0], target="prod4")
display(f"₱{menu['Hirono Limited Edition: Mini Backpack']:.2f}", target="price4")

display(special_editions[1], target="prod5")
display(f"₱{menu['Hirono Collaboration: The Little Prince']:.2f}", target="price5")

# ===============================
# Display Business Hours
# ===============================
display(f"Open: {business_hours[0]} – {business_hours[1]}", target="openingHours")

# ===============================
# Display Delivery / Pickup Info
# ===============================
status_message = []

if has_delivery:
    status_message.append("Delivery")
if has_pickup:
    status_message.append("Store Pickup")
if is_physical_store:
    status_message.append("Walk-in")

# Join all available options into one line
if status_message:
    display("Available: " + " & ".join(status_message), target="orderType")
else:
    display("No service options available", target="orderType")
