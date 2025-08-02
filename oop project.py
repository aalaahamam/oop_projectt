class person:
    def __init__(self , name , money, mood, healthRate):
        
        self.name=name,
        self.money=money,
        self.mood=mood,
        self.healthRate = min(max(healthRate, 0), 100)
        
        
# - methods (sleep, eat, buy).
#   sleep(hours):-Method in Person Class(7 hours → happy, <7hours → tired, >7hours →Lazy)
    def sleep(self,hours):
        if hours==7:
            self.mood='happy'
        elif hours<7:
            self.mood='tired'
        else :
            self.mood='lazy'

# - Method in Person Class(3 meals → 100% hth , 2 meals →75% , 1 meal→ 50%)
    def eat(self,meal):
        if meal==3:
            self.healthRate= 100
        elif meal==2 :
            self.healthRate= 75
        elif meal==1 :
            self.healthRate= 50
# - Method in Person Class(1 item → decrease money 10L.E)
    def buy(self,item):
        self.money -=item*10

# ////////////////////////////////////////////////////

class Employee(person):
    def __init__(self, name, money, mood, healthRate, id, car, email, salary, distanceToWork):
        super().__init__(name, money, mood, healthRate)
        self.id = id
        self.car = car
        self.email = email
        self.salary = max(salary, 1000)
        self.distanceToWork = distanceToWork

    def work(self, hours):
        if hours == 8:
            self.mood = "happy"
        elif hours > 8:
            self.mood = "tired"
        else:
            self.mood = "lazy"

    def drive(self, distance):
        self.car.run(self.car.velocity, distance)

    def refuel(self, gasAmount=100):
        self.car.fuelRate += gasAmount

    def send_mail(self, to, subject, body, receiver_name):
        print(f"Sending email to {to}")
        print(f"Subject: {subject}")
        print(f"Body: {body}")
        print(f"Dear {receiver_name}")
    
    
class Office:
    employeesNum = 0

    def __init__(self, name):
        self.name = name
        self.employees = []

    def get_all_employees(self):
        return self.employees

    def get_employee(self, empId):
        for emp in self.employees:
            if emp.id == empId:
                return emp
        return None

    def hire(self, employee):
        self.employees.append(employee)
        Office.employeesNum += 1

    def fire(self, empId):
        emp = self.get_employee(empId)
        if emp:
            self.employees.remove(emp)
            Office.employeesNum -= 1

    def deduct(self, empId, deduction):
        emp = self.get_employee(empId)
        if emp:
            emp.salary -= deduction
            print(f"{emp.name} salary decreased by {deduction}. New salary: {emp.salary}")

    def reward(self, empId, reward):
        emp = self.get_employee(empId)
        if emp:
            emp.salary += reward
            print(f"{emp.name} salary increased by {reward}. New salary: {emp.salary}")

    def check_lateness(self, empId, moveHour):
        emp = self.get_employee(empId)
        if emp:
            is_late = Office.calculate_lateness(9, moveHour, emp.distanceToWork, emp.car.velocity)
            if is_late:
                self.deduct(empId, 10)
                print(f"{emp.name} is late.")
            else:
                self.reward(empId, 10)
                print(f"{emp.name} is on time.")

    @staticmethod
    def calculate_lateness(targetHour, moveHour, distance, velocity):
        if velocity <= 0:
            return True
        travel_time = distance / velocity
        arrival_time = moveHour + travel_time
        return arrival_time > targetHour

    @classmethod
    def change_emps_num(cls, num):
        cls.employeesNum = num




class Car:
    def __init__(self, name, fuelRate, velocity):
        self.name = name
        self._fuelRate = min(max(fuelRate, 0), 100)
        self._velocity = min(max(velocity, 0), 200)

    @property
    def fuelRate(self):
        return self._fuelRate

    @fuelRate.setter
    def fuelRate(self, value):
        self._fuelRate = min(max(value, 0), 100)

    @property
    def velocity(self):
        return self._velocity

    @velocity.setter
    def velocity(self, value):
        self._velocity = min(max(value, 0), 200)

    def run(self, velocity, distance):
        self.velocity = velocity
        max_distance_possible = (self.fuelRate / 10) * 10
        actual_distance = min(distance, max_distance_possible)
        fuel_consumed = (actual_distance / 10) * 10
        self.fuelRate -= fuel_consumed
        remaining_distance = distance - actual_distance
        self.stop(remaining_distance)

    def stop(self, remaining_distance):
        self.velocity = 0
        if remaining_distance > 0:
            print(f"Car stopped before destination. Remaining distance: {remaining_distance} km.")
        else:
            print("Car has arrived at destination.")

samy_car = Car(name="Fiat128", fuelRate=80, velocity=60)

samy = Employee(
    name="Samy",
    money=5000,
    mood="",
    healthRate=80,
    id=1,
    car=samy_car,
    email="samy@iti.org",
    salary=6000,
    distanceToWork=20
)

iti_office = Office(name="ITISmartVillage")
iti_office.hire(samy)

iti_office.check_lateness(empId=1, moveHour=7)
samy.drive(20)

    
    
    