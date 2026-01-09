class Flight:
    def __init__(self,flight_number,origin,destination,coordinates):
        self.flight_number=flight_number
        self.origin=origin
        self.destination=destination
        self.coordinates=coordinates
        self.__manifest=(flight_number,origin,destination,coordinates)

    def get_manifest(self):
        return self.__manifest

    def display_flight_info(self):
        flight_number,origin,destination,coordinates=self.__manifest
        print(f"Flight details are flight_number=>{flight_number} | origin=>{origin} | destination=>{destination} | coordinates=>{coordinates}")
        

    def check_destination(self,city_name):
        return self.__manifest[2]==city_name

    def update_origin(self,new_city):
        try:
            self.__manifest[1]= new_city
        except:
            print("You are not allowed to update the city once stored")