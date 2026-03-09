import re
from datetime import datetime
import requests


class Destination:
    """
   A travel destination within a trip.

    Attributes:
        city: String name of the destination city.
        country: String country shared by all Destination instances.
    """
    # class attribute shared by all instances of Destination
    country = "Portugal"

    def __init__(self, city):
        self.city = city
        # instance attribute that belongs to the object created from the class

    def __str__(self):
        return f"{self.city}, {Destination.country}"


class Trip:
    """
    Represents a travel trip.

    Attributes:
        name: String name of the trip.
        start_date: Trip start date.
        end_date: Trip end date.
        destinations: List of Destination objects.
    """
    def __init__(self, name, start_date, end_date):
        # instance attributes for the trip, these will be unique to each instance of the Trip class
        self.name = name
        self.start_date = start_date
        self.end_date = end_date
        self.destinations = []
        # initialize an empty list to hold the destinations for the trip

    def add_destination(self, *destinations):  # adds one or multiple destinations, *destinations allows multiple arguments
        """
        Adds one or more destinations to the trip.

        Args: *destinations: Variable number of Destination objects to add to the trip."""
        for destination in destinations:
            self.destinations.append(destination)  # add a destination to the list of destinations for the trip

    def __len__(self):
        """Returns the number of destinations in the trip.
        Returns:
            int: The number of destinations in the trip.
        """
        return len(self.destinations)  # return the number of destinations in the trip

    def duration(self):
        """Calculates the duration of the trip in days.
        Returns:
            int: The duration of the trip in days."""
        return (self.end_date - self.start_date).days  # calculate the duration of the trip in days

    def __str__(self):
        # if there are no destinations, return a string indicating that there are no destinations planned for the trip
        if len(self.destinations) == 0:
            destinations_text = "No destinations added yet"
        else:
            destinations_text = "\n" .join(str(d) for d in self.destinations)  # convert destinations to string and by join the string with space and comma

        # Format datetime objects as strings in YYYY-MM-DD format for display
        start_str = self.start_date.strftime("%Y-%m-%d")
        end_str = self.end_date.strftime("%Y-%m-%d")

        return (
            f"Trip: {self.name}\n"
            f"Start Date: {start_str}\n"
            f"End Date: {end_str}\n"
            f"Destinations: \n{destinations_text}"
            )


class trip_manager:
    """Manages multiple trips.
    Stores trips in a list
    """
    def __init__(self):
        self.trips = []  # initialize an empty list to hold the trips created by the manager

    def add_trip(self, trip):
        self.trips.append(trip)  # add a trip to the list of trips managed by the manager

    def list_trips(self):
        return self.trips  # return the list of trips, this allows other parts of the program to access the trips managed by the manager


def date_validation(date_text):
    """
    Validates that a date string is in the format YYYY-MM-DD.
    Args:
        date_text: The date string to validate.
    Returns:
        bool: True if the date string is valid, else it is False.
    """
    pattern = r"^\d{4}-\d{2}-\d{2}$" #regex pattern to match YYYY-MM-DD format
    return re.match(pattern, date_text) is not None #return True if the date string matches the pattern, otherwise return False


def get_portugal_holidays(year):
    """
    Get public holidays in portugal in current year.
    Args:
        year: The year for which to retrieve holidays.
    Returns:
        list: a list of dictionaries containing holiday information.
    """
    url = f"https://date.nager.at/api/v3/PublicHolidays/{year}/PT"
    # with Nager.Date API we get public holidays for Portugal for a given year
    response = requests.get(url)
    data = response.json()
    return data


def show_menu():
    print("\n -- Portugal Trip Planner Menu --")
    print("1. Create a new trip")
    print("2. Add a destination to a trip")
    print("3. Show all trips")
    print("4. Show Portugal's Holidays")
    print("5. Exit")


def main():
    print("Portugal Trip Planner")

    manager = trip_manager()  # create an instance of the trip manager to manage our trips

    runing = True  # variable to control the main loop of the program, we will set this to False when the user chooses to exit the program

    while runing:
        show_menu()  # display the menu to the user

        choice = input("\n Enter your choice: ")  # get the user's choice from the menu

    # Option 1: Create new trip
        if choice == "1":
            name = input("Enter the name of the trip: ")
            start_date = input("Enter the start date (YYYY-MM-DD): ")
            end_date = input("Enter the end date (YYYY-MM-DD): ")

            # check valid date format
            if not date_validation(start_date) or not date_validation(end_date):
                print("\n")
                print("!!!Invalid date format. Please use YYYY-MM-DD.\n")
                continue  # if the date format is invalid, skip the rest of the loop and show the menu again

            # convert the start and end date strings to date objects, if date is not in format it will raise a ValueError and crash
            start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
            end_date = datetime.strptime(end_date, "%Y-%m-%d").date()

            if start_date > end_date:  # check if the start date is after the end date, which would be invalid for a trip
                print("\n")
                print("Start date cannot be after end date. \n")
                continue  # if the start date is after the end date, skip the rest of the loop and show the menu again

            trip = Trip(name, start_date, end_date)  # create a new trip with the user's input
            manager.add_trip(trip)  # add the new trip to the trip manager
            print("Trip created successfully!\n")

    # Option 2: Add a destination to a trip
        elif choice == "2":
            trips = manager.list_trips()  # get the list of trips from the trip manager
            if len(trips) == 0:
                print("No trips available. Please create a trip first.\n")
            else:
                #show trips with index so user can select which trip to add a destination to
                for i in range(len(trips)):
                    print(i, " -", trips[i].name)  # print the index and name of each trip

                selected = int(input("Select a trip by index: "))  # get the user's selection for which trip to add a destination to

                city = input("Destination cities (separated by commas): ")
                cities_list = city.split(",")  # split the input string into a list of cities based on commas

                destinations = []

                for city in cities_list:
                    city = city.strip()  # remove spaces
                    destination = Destination(city)  # create a new destination object for each city
                    destinations.append(destination)  # add the destination to the list of destinations to be added to the trip

                # Use * to unpack list into arguments
                trips[selected].add_destination(*destinations) # add the new destination to the selected trip
                print("\nDestination added successfully!\n")

    # Option 3: Show all trips
        elif choice == "3":
            trips = manager.list_trips()  # get the list of trips from the trip manager

            if len(trips) == 0:
                print("No trips planned yet.\n")
            else:
                print("\n-- All Trips --")
                for trip in trips:
                    print(trip)  # print the details of each trip
                    print("Number of destinations:", len(trip))
                    print("Duration of trip:", trip.duration(), "days")
                    print("\n")

    # Option 4: Get city information using an API
        elif choice == "4":
            current_year = datetime.now().year  # Get current year automatically
            holidays = get_portugal_holidays(current_year)  # Get holidays for the current year
            print(f"\nPortugal public holidays in {current_year}:\n")
            for holiday in holidays:
                print(f"{holiday['date']}: {holiday['localName']}")  # Print each holiday's date and name
            print("\n")

    # Option 5: Exit the program
        elif choice == "5":
            print("\n Exiting the trip manager. Goodbye!\n")
            runing = False  # set running to False to exit the main loop and end the program
        else:
            print("Invalid choice. Please try again.\n")


# entry point of program, this ensures main() is called when the script is run directly
if __name__ == "__main__":
    main()
