# Classes
import copy


class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        # private fields
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0
        self.__delivery_fee = 0
        # public property
        self.destination = destination
        # use the setters so the validation is applied
        self.set_description(description)
        self.set_weight(weight)
        self.update_delivery_fee(delivery_fee)

    # TrackingCode: read-only (getter only)
    def get_tracking_code(self):
        return self.__tracking_code

    # Description: getter + setter with validation
    def get_description(self):
        return self.__description

    def set_description(self, description):
        if len(description) > 0:
            self.__description = description
        else:
            print("Invalid description")

    # Weight: getter + setter with validation
    def get_weight(self):
        return self.__weight

    def set_weight(self, weight):
        if weight > 0:
            self.__weight = weight
        else:
            print("Invalid weight")

    # DeliveryFee: public getter, private setter
    def get_delivery_fee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, fee):
        self.__delivery_fee = fee

    # EstimatedCost: calculated = DeliveryFee + (Weight * 5)
    def get_estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    # updates the fee only when newFee > 0
    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)
        else:
            print("Invalid fee")

    def print_shipment(self):
        print("Tracking Code:", self.__tracking_code)
        print("Description:", self.__description)
        print("Weight:", self.__weight, "KG")
        print("Delivery Fee:", self.__delivery_fee, "EGP")
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")


class DeliveryCenter:
    def __init__(self):
        # up to 10 shipments
        self.__shipments = [None] * 10

    # indexer (get): returns None if the index is invalid
    def __getitem__(self, index):
        if index < 0 or index >= 10:
            return None
        return self.__shipments[index]

    # indexer (set): does nothing if the index is invalid
    def __setitem__(self, index, shipment):
        if index < 0 or index >= 10:
            return
        self.__shipments[index] = shipment

    # adds the shipment to the first available position
    def add_shipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


# Input functions
def input_string(message):
    text = input(message)
    while len(text) == 0:
        print("Value cannot be empty")
        text = input(message)
    return text


def input_positive_int(message):
    number = int(input(message))
    while number <= 0:
        print("Value must be greater than 0")
        number = int(input(message))
    return number


# main
def main():
    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b + c. Read 3 shipments, create each one and add it to the center
    for i in range(1, 4):
        print(f"Enter Shipment {i} Data")
        code = input_string("Tracking Code: ")
        description = input_string("Description: ")
        weight = input_positive_int("Weight: ")
        fee = input_positive_int("Delivery Fee: ")
        city = input_string("City: ")
        street = input_string("Street: ")
        building = input_positive_int("Building Number: ")

        address = DeliveryAddress(city, street, building)
        shipment = Shipment(code, description, weight, fee, address)

        if center.add_shipment(shipment):
            print("\nShipment added successfully.\n")
        else:
            print("\nDelivery center is full.\n")

    # d. Print the three shipments using the indexer
    print("--- All Shipments ---")
    for i in range(3):
        center[i].print_shipment()
        print()

    # e. Ask for a tracking code
    search_code = input("Enter a tracking code to search: ")

    # f. Print the shipment if found, otherwise "Shipment not found."
    found = None
    for i in range(10):
        s = center[i]
        if s is not None and s.get_tracking_code() == search_code:
            found = s
            break

    if found is not None:
        print("Shipment found:", found.get_tracking_code(), "-", found.get_description())
    else:
        print("Shipment not found.")

    # g. DeliveryAddress copy behavior
    print("\n--- DeliveryAddress Copy ---")
    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    address2 = copy.copy(address1)  # real copy (a new object with the same values)
    address2.city = "Alexandria"
    address2.street = "Corniche Street"
    address2.building_number = 99
    print("Original:", address1.get_full_address())
    print("Copy:", address2.get_full_address())


main()
