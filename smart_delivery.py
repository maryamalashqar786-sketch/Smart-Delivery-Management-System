class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return str(self.BuildingNumber) + " " + self.Street + ", " + self.City


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, address):
        self.__tracking_code = tracking_code
        self.Description = description
        self.Weight = weight
        self.__set_delivery_fee(delivery_fee)
        self.Destination = destination
        self.DeliveryAddress = address

    def get_tracking_code(self):
        return self.__tracking_code

    def get_description(self):
        return self.__description

    def set_description(self, description):
        if not isinstance(description, str) or description.strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = description

    def get_weight(self):
        return self.__weight

    def set_weight(self, weight):
        self.__weight = valid_number(weight)

    def get_delivery_fee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, fee):
        self.__delivery_fee = valid_number(fee)

    def get_destination(self):
        return self.__destination

    def set_destination(self, destination):
        if not isinstance(destination, str) or destination.strip() == "":
            raise ValueError("Destination cannot be empty.")
        self.__destination = destination

    def get_address(self):
        return self.__address

    def set_address(self, address):
        if not isinstance(address, DeliveryAddress):
            raise ValueError("A delivery address is required.")
        if not isinstance(address.City, str) or address.City.strip() == "":
            raise ValueError("City cannot be empty.")
        if not isinstance(address.Street, str) or address.Street.strip() == "":
            raise ValueError("Street cannot be empty.")
        if not isinstance(address.BuildingNumber, int):
            raise ValueError("Building number must be a whole number.")
        self.__address = address

    def get_estimated_cost(self):
        return self.DeliveryFee + self.Weight * 5

    # Public properties connected to the getters and setters.
    TrackingCode = property(get_tracking_code)
    Description = property(get_description, set_description)
    Weight = property(get_weight, set_weight)
    DeliveryFee = property(get_delivery_fee)
    Destination = property(get_destination, set_destination)
    DeliveryAddress = property(get_address, set_address)
    EstimatedCost = property(get_estimated_cost)

    def UpdateDeliveryFee(self, new_fee):
        try:
            self.__set_delivery_fee(new_fee)
            return True
        except ValueError:
            return False

    def print_common_details(self):
        print("Tracking Code :", self.TrackingCode)
        print("Description   :", self.Description)
        print("Weight        :", self.Weight, "KG")
        print("Delivery Fee  :", self.DeliveryFee, "EGP")
        print("Destination   :", self.Destination)
        print("Address       :", self.DeliveryAddress.GetFullAddress())

    def PrintShipment(self):
        self.print_common_details()
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class StandardShipment(Shipment):
    def PrintShipment(self):
        print("Standard Shipment\n")
        super().PrintShipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, address)
        self.ExtraFee = extra_fee

    def get_extra_fee(self):
        return self.__extra_fee

    def set_extra_fee(self, extra_fee):
        self.__extra_fee = valid_number(extra_fee, True)

    def get_estimated_cost(self):
        return super().get_estimated_cost() + self.ExtraFee

    ExtraFee = property(get_extra_fee, set_extra_fee)
    EstimatedCost = property(get_estimated_cost)

    def PrintShipment(self):
        print("Express Shipment\n")
        self.print_common_details()
        print("Extra Fee     :", self.ExtraFee, "EGP")
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, address)
        self.DestinationCountry = destination_country
        self.CustomsFee = customs_fee

    def get_destination_country(self):
        return self.__destination_country

    def set_destination_country(self, country):
        if not isinstance(country, str) or country.strip() == "":
            raise ValueError("Destination country cannot be empty.")
        self.__destination_country = country

    def get_customs_fee(self):
        return self.__customs_fee

    def set_customs_fee(self, customs_fee):
        self.__customs_fee = valid_number(customs_fee, True)

    def get_estimated_cost(self):
        return super().get_estimated_cost() + self.CustomsFee

    DestinationCountry = property(get_destination_country, set_destination_country)
    CustomsFee = property(get_customs_fee, set_customs_fee)
    EstimatedCost = property(get_estimated_cost)

    def PrintShipment(self):
        print("International Shipment\n")
        self.print_common_details()
        print("Destination Country :", self.DestinationCountry)
        print("Customs Fee         :", self.CustomsFee, "EGP")
        print("Estimated Cost      :", self.EstimatedCost, "EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.CenterName = center_name
        self.__shipments: list[Shipment | None] = [None] * 20

    def indexer(self, index, shipment: Shipment | None = None) -> Shipment | None:
        if not isinstance(index, int) or index < 0 or index >= len(self.__shipments):
            return None
        if shipment is None:
            return self.__shipments[index]
        self.__shipments[index] = shipment
        return None

    def AddShipment(self, shipment: Shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def FindShipment(self, tracking_code) -> Shipment | None:
        for shipment in self.__shipments:
            if shipment is not None and shipment.TrackingCode == tracking_code:
                return shipment
        return None

    def RemoveShipment(self, tracking_code):
        for i in range(len(self.__shipments)):
            shipment = self.__shipments[i]
            if shipment is not None and shipment.TrackingCode == tracking_code:
                self.__shipments[i] = None
                return True
        return False

    def PrintAllShipments(self):
        print("=" * 42)
        print("Delivery Center :", self.CenterName)
        print("=" * 42)
        count = 0
        for i in range(len(self.__shipments)):
            shipment = self.indexer(i)
            if shipment is not None:
                if count > 0:
                    print("\n" + "-" * 42 + "\n")
                shipment.PrintShipment()
                count = count + 1
        if count == 0:
            print("No shipments in this center.")
        print()


def valid_number(value, allow_zero=False):
    try:
        number = float(value)
    except (ValueError, TypeError):
        raise ValueError("Please enter a valid number.")
    if not -float("inf") < number < float("inf"):
        raise ValueError("Please enter a finite number.")
    if number < 0 or (number == 0 and not allow_zero):
        if allow_zero:
            raise ValueError("Number must be zero or greater.")
        raise ValueError("Number must be greater than zero.")
    return number


def read_number(message, allow_zero=False):
    while True:
        try:
            return valid_number(input(message), allow_zero)
        except ValueError as error:
            print(error)


def read_text(message):
    value = input(message).strip()
    while value == "":
        print("This field cannot be empty.")
        value = input(message).strip()
    return value


def read_address():
    city = read_text("City: ")
    street = read_text("Street: ")
    while True:
        try:
            building = int(input("Building Number: "))
            if building > 0:
                return DeliveryAddress(city, street, building)
        except ValueError:
            pass
        print("Please enter a positive whole number.")


def read_shipment(shipment_type):
    print("--- " + shipment_type + " Shipment Data ---")
    code = read_text("Tracking Code: ")
    description = read_text("Description: ")
    weight = read_number("Weight: ")
    fee = read_number("Delivery Fee: ")
    destination = read_text("Destination: ")
    address = read_address()

    if shipment_type == "Standard":
        return StandardShipment(code, description, weight, fee, destination, address)
    if shipment_type == "Express":
        extra_fee = read_number("Extra Fee: ", True)
        return ExpressShipment(code, description, weight, fee, destination,
                               address, extra_fee)
    country = read_text("Destination Country: ")
    customs_fee = read_number("Customs Fee: ", True)
    return InternationalShipment(code, description, weight, fee, destination,
                                 address, country, customs_fee)


def main():
    name = read_text("Enter Delivery Center Name: ")
    center = DeliveryCenter(name)
    print()
    standard = read_shipment("Standard")
    print()
    express = read_shipment("Express")
    print()
    international = read_shipment("International")
    print()

    shipments = [standard, express, international]
    for shipment in shipments:
        if center.AddShipment(shipment):
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full.")
    print()
    center.PrintAllShipments()
    code = input("Enter a tracking code to search: ").strip()
    found = center.FindShipment(code)
    if found is not None:
        print("Shipment found:", found.TrackingCode, "-", found.Description)
        found.PrintShipment()
    else:
        print("Shipment not found.")
    print()

    code = input("Enter a tracking code to remove: ").strip()
    if center.RemoveShipment(code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found.")
    print()


    print("--- Remaining Shipments ---")
    center.PrintAllShipments()


    print("--- DeliveryAddress Copy Behavior ---")
    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    address2 = address1
    address2.City = "Alexandria"
    print("Original:", address1.GetFullAddress())
    print("Reference:", address2.GetFullAddress())

    address3 = DeliveryAddress(address1.City, address1.Street,
                               address1.BuildingNumber)
    address3.City = "Giza"
    print("Original after independent copy:", address1.GetFullAddress())
    print("Independent copy:", address3.GetFullAddress())

main()
