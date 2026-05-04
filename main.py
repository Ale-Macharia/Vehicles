from abc import abstractmethod

class Vehicle:
    def __init__(self, color, doors, engine, vehicle_type):
        self.color = color
        self.doors = doors
        self.engine = engine
        self.vehicle = vehicle_type

    @abstractmethod
    def move(self):
        print(f'{self.vehicle} has a {self.engine} engine and has Started. \nNow Moving')

class Track(Vehicle):
    def __init__(self, color, doors, engine, vehicle_type, bed_size):
        super().__init__(color, doors, engine, vehicle_type)
        self.bed = bed_size


class Bike(Vehicle):
    def __init__(self, color, doors, engine, vehicle_type):
        super().__init__(color, doors, engine, vehicle_type)
        self.doors = 0

bike = Bike('Black', 0,'V2', 'Kawasaki_Ninja')
bike.move()

   
track = Track('Red', 3 , '12 Piston', 'Mercedes_Track', '3 by 6')
track.move()
