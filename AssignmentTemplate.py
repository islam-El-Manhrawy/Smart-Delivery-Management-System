# Classes
import copy


class DeliveryAddress:
    def __init__(self, town, lane, door_no):
        self.town = town
        self.lane = lane
        self.door_no = door_no

    def get_full_address(self):
        return f"{self.door_no} {self.lane}, {self.town}"


class Shipment:
    def __init__(self, parcel_tag, blurb, heft, toll, drop_point):
        # private fields
        self.__parcel_tag = parcel_tag
        self.__blurb = ""
        self.__heft = 0
        self.__toll = 0
        # public property
        self.drop_point = drop_point
        # use the setters so the validation is applied
        self.set_description(blurb)
        self.set_weight(heft)
        self.update_delivery_fee(toll)

    # TrackingCode: read-only (getter only)
    def get_tracking_code(self):
        return self.__parcel_tag

    # Description: getter + setter with validation
    def get_description(self):
        return self.__blurb

    def set_description(self, new_blurb):
        if len(new_blurb) > 0:
            self.__blurb = new_blurb
        else:
            print("Invalid description")

    # Weight: getter + setter with validation
    def get_weight(self):
        return self.__heft

    def set_weight(self, new_heft):
        if new_heft > 0:
            self.__heft = new_heft
        else:
            print("Invalid weight")

    # DeliveryFee: public getter, private setter
    def get_delivery_fee(self):
        return self.__toll

    def __stamp_toll(self, amount):
        self.__toll = amount

    # EstimatedCost: calculated = DeliveryFee + (Weight * 5)
    def get_estimated_cost(self):
        return self.__toll + (self.__heft * 5)

    # updates the fee only when newFee > 0
    def update_delivery_fee(self, fresh_toll):
        if fresh_toll > 0:
            self.__stamp_toll(fresh_toll)
        else:
            print("Invalid fee")

    def print_shipment(self):
        print("Tracking Code:", self.__parcel_tag)
        print("Description:", self.__blurb)
        print("Weight:", self.__heft, "KG")
        print("Delivery Fee:", self.__toll, "EGP")
        print("Destination:", self.drop_point.get_full_address())
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")


class DeliveryCenter:
    def __init__(self):
        # up to 10 shipments
        self.__bays = [None] * 10

    # indexer (get): returns None if the index is invalid
    def __getitem__(self, pos):
        if pos < 0 or pos >= 10:
            return None
        return self.__bays[pos]

    # indexer (set): does nothing if the index is invalid
    def __setitem__(self, pos, pkg):
        if pos < 0 or pos >= 10:
            return
        self.__bays[pos] = pkg

    # adds the shipment to the first available position
    def add_shipment(self, pkg):
        for k in range(10):
            if self.__bays[k] is None:
                self.__bays[k] = pkg
                return True
        return False


# Input functions
def ask_words(prompt_msg):
    reply = input(prompt_msg)
    while len(reply) == 0:
        print("Value cannot be empty")
        reply = input(prompt_msg)
    return reply


def ask_positive_whole(prompt_msg):
    figure = int(input(prompt_msg))
    while figure <= 0:
        print("Value must be greater than 0")
        figure = int(input(prompt_msg))
    return figure


# main
def main():
    # a. Create a DeliveryCenter
    hub = DeliveryCenter()

    # b + c. Read 3 shipments, create each one and add it to the center
    for round_no in range(1, 4):
        print(f"Enter Shipment {round_no} Data")
        tag_in = ask_words("Tracking Code: ")
        blurb_in = ask_words("Description: ")
        heft_in = ask_positive_whole("Weight: ")
        toll_in = ask_positive_whole("Delivery Fee: ")
        town_in = ask_words("City: ")
        lane_in = ask_words("Street: ")
        door_in = ask_positive_whole("Building Number: ")

        spot = DeliveryAddress(town_in, lane_in, door_in)
        crate = Shipment(tag_in, blurb_in, heft_in, toll_in, spot)

        if hub.add_shipment(crate):
            print("\nShipment added successfully.\n")
        else:
            print("\nDelivery center is full.\n")

    # d. Print the three shipments using the indexer
    print("--- All Shipments ---")
    for k in range(3):
        hub[k].print_shipment()
        print()

    # e. Ask for a tracking code
    needle = input("Enter a tracking code to search: ")

    # f. Print the shipment if found, otherwise "Shipment not found."
    catch = None
    for k in range(10):
        peek = hub[k]
        if peek is not None and peek.get_tracking_code() == needle:
            catch = peek
            break

    if catch is not None:
        print("Shipment found:", catch.get_tracking_code(), "-", catch.get_description())
    else:
        print("Shipment not found.")

    # g. DeliveryAddress copy behavior
    print("\n--- DeliveryAddress Copy ---")
    twin_a = DeliveryAddress("Cairo", "Tahrir Street", 15)
    twin_b = copy.copy(twin_a)  # real copy (a new object with the same values)
    twin_b.town = "Alexandria"
    twin_b.lane = "Corniche Street"
    twin_b.door_no = 99
    print("Original:", twin_a.get_full_address())
    print("Copy:", twin_b.get_full_address())


main()
