# class Car:
    
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
        
#     def full_name(self):
#         return f"{self.brand} {self.model}"
        
        
# MyCar = Car("Toyota", "Corolla")
# print(MyCar.brand)  # Output: Toyota
# print(MyCar.model)  # Output: Corolla
# print(MyCar.full_name())  # Output: Toyota Corolla

# class employee:
    
#     def __init__(self, name, salary, degination):
#         self.name = name
#         self.salary = salary
#         self.degination = degination
        
#     def all_info(self):
#         return f"Name: {self.name}, Salary: {self.salary}, Degination: {self.degination}"
    
#     def height(self, height):
#         return f"{self.name} is {height} cm tall."
    
        
# emp1=employee("John Doe", 50000, "Software Engineer")
# emp2=employee("Jane Smith", 60000, "Data Scientist")
# print(emp1.all_info())
# print(emp1.height(180))


# highest_paid_employee = emp1 if emp1.salary > emp2.salary else emp2
# print(f"The highest paid employee is: {highest_paid_employee.name}")

# class circle:
#     pi = 3.14
    
#     def __init__(self, radius):
#         self.radius = radius
        
#     def area(self):
#         return circle.pi * (self.radius ** 2)
    
#     def circumference(self):
#         return 2 * circle.pi * self.radius

# my_circle = circle(5)
# print(f"Area of the circle: {my_circle.area()}")  # Output: Area of the circle: 78.5
# print(f"Circumference of the circle: {my_circle.circumference()}")  # Output: Circumference of the circle: 31.400000000000002

# class BankAccount:
#     bank_name = "Global Bank"
    
#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.balance = balance
        
#     def current_balance(self):
#         return f"{self.account_holder} has a balance of ${self.balance} at {BankAccount.bank_name}."
    
#     def deposit(self, amount):
#         self.balance += amount
#         return f"{amount} deposited. New balance: ${self.balance}."
    
#     def withdraw(self, amount):
#         if amount > self.balance:
#             return "Insufficient funds"
#         self.balance -= amount
#         return f"{amount} withdrawn. New balance: ${self.balance}."
    
# account1 = BankAccount("Alice", 1000)
# print(account1.current_balance())  # Output: Alice has a balance of $1000 at Global Bank.
# print(account1.deposit(500))  # Output: 500 deposited. New balance: $1500.
# print(account1.withdraw(200))  # Output: 200 withdrawn. New balance: $1300.

# class Laptop:
    
#     def __init__(self, brand, price):
#         self.brand =brand 
#         self.price = price
        
        
# laptop1 = Laptop("Dell", 800)
# laptop2 = Laptop("HP", 900)

# cheapest_laptop= laptop1 if laptop1.price < laptop2.price else laptop2
# print(f"The cheapest laptop is: {cheapest_laptop.brand} with a price of ${cheapest_laptop.price}.")

# class Movie:
    
#     def __init__(self, name, rating, year):
#         self.name = name
#         self.rating = rating
#         self.year = year
        
# movie1 = Movie("Inception", 8.8, 2010)
# movie2 = Movie("The Dark Knight", 9.0, 2008)
# movie3 = Movie("Interstellar", 8.6, 2014)
# movie4 = Movie("The Shawshank Redemption", 7.3, 1994)
# movies = [movie1, movie2, movie3, movie4]

# average_rating = 8
# highly_rated_movies = [movie for movie in movies if movie.rating > average_rating]
# print(f"Highly rated movies: {[movie.name for movie in highly_rated_movies]}")

# class Course:
    
#     def __init__(self, course_name, course_code, credits):
#         self.course_name = course_name
#         self.course_code = course_code
#         self.credits = credits
        
# course1 = Course("Introduction to Computer Science", "CS101", 3)
# course2 = Course("Data Structures and Algorithms", "CS201", 4)
# course3 = Course("Database Systems", "CS301", 3)
# course4 = Course("Operating Systems", "CS401", 4)
# courses = [course1, course2, course3, course4]

# total_credits=sum(course.credits for course in courses )
# print(f"Total credits for all courses: {total_credits}")

# class product:
    
#     def __init__(self, product_name, price, quantity):
#         self.product_name = product_name
#         self.price = price
#         self.quantity = quantity
        
#     def total_cost(self):
#         return self.price * self.quantity
    
# product1 = product("Laptop", 800, 2)
# product2 = product("Smartphone", 500, 3)

# print(f"Total cost of {product1.product_name}: ${product1.total_cost()}")  # Output: Total cost of Laptop: $1600
# print(f"Total cost of {product2.product_name}: ${product2.total_cost()}")  # Output: Total cost of Smartphone: $1500

class Patient:
    
    def __init__(self, name, age, disease):
        self.name = name
        self.age = age
        self.disease = disease
        
    def patient_info(self):
        return f"Name: {self.name}, Age: {self.age}, Disease: {self.disease}"
    
patient1 = Patient("Alice", 30, "Flu")
patient2 = Patient("Bob", 45, "Diabetes")
patient3 = Patient("Charlie", 65, "Hypertension")
patient4 = Patient("David", 75, "Asthma")
patients = [patient1, patient2, patient3, patient4]

Old_patients= [patient for patient in patients if patient.age > 60]
print(f"Old patients:{[patient.name for patient in Old_patients]}")

