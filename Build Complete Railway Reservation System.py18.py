#Lab1
#Task1
#Create Variables
from asyncio import Task


train_name="Rajdhani Express"
train_number=12951
source_station="Mumbai"
destination_station="Delhi"
ticket_price=2450.75

#Task2
#Display it
print("Welcome To Indian Railway Reservation System")
print("Train_Name:",train_name)
print("Train_Number:",train_number)
print("Source_Station:",source_station)
print("Ticket_Price:",ticket_price)

#Identify its data types
print(type(train_name))
print(type(train_number))
print(type(source_station))
print(type(ticket_price))

#create identifier & literal 
Passenger_Name="Rahul Sharma"
Seat_Number="B2-45"
Is_Confirmed=True

#Type _Casting 

#Float to integer
ticket_price_integer=int(ticket_price)
print(type(ticket_price_integer))

#integer data to string 
train_number_string=str(train_number)
print(type(train_number_string))


#Task5:-

# #Railway Reservation output System

#Passenger Information
passenger_name="Rahul Sharma"

#Ticket_confirmation_status
#confirmation_status=True


#Task6:-
Passenger_Name="Rahul Sharma"
Seat_Number="B2-45"
confirmation_status="Confirmed"

#Display Ticket
print("------Railway Ticket-----")
print("passenger Name:",Passenger_Name)
print("Seat_Number:",Seat_Number)
print("Ticket Status:",confirmation_status)
print("--------------------------")

# Lab 2
#Task1:Store Passenger Details
passenger_name="Rahul Sharma" 
passenger_age=28
gender="male"
mobile_number=9876543210

#Display Passenger Details using print()
print("Passenger Name:",passenger_name)
print("Passenger age:",passenger_age)
print("Gnder:",gender)
print("Mobile Number:",9876543210)

#Task2:Store ticket price & Seat Number

train_name =  "Rajdhani Express"
seat_number =  "B2-45"
ticket_price = 2450
journey_date = "25-May-2026"

#Display TIcket

print("Train_Name:",train_name)
print("Seat_Number:",seat_number)
print("Ticket_Price:",ticket_price)
print("Journey_Date:",journey_date)

#Task3:perform Ticket Fare Calculations

number_of_passenger = 3
ticket_price = 2450

Total_Fare=number_of_passenger*ticket_price
print("Total_Fare:",Total_Fare)

#Task4:Calculate GST on Ticket Fare 

gst_percentage=5
gst_amount=(Total_Fare*gst_percentage)/100
print("Gst_Amount:",gst_amount)

Total_Payable_Amount=Total_Fare + gst_amount
print("Total_Amount:",Total_Payable_Amount)

#Task 5 

#Display Complete Railway Ticket Info

print("---Indian Railway Ticket---")
print("Passenger Name:",passenger_name)
print("Train_Name:",train_name)
print("Seat_Number:",seat_number)
print("Journey_Date:",journey_date)
print("Passengers:",number_of_passenger)
print("Ticket_Fare:",Total_Fare)
print("Gst_Amount:",gst_amount)
print("Total_Amount:",Total_Payable_Amount)
print("------------------")

#Lab4
#Task1:Build Basic Ticket Checker 
passenger_name="Rahul Sharma"
ticket_status="Confirmed"

if ticket_status=="Confirmed":
    print("Ticket is Confirmed")

#Task2 : if else ticket for verification Apply

Waiting_List=3

if(Waiting_List==0):
    print("Ticket Is Confirmed")
else:
    print("Ticket is in waiting list")

#Use Elif Statemnet for multiple Ticekt Condition

ticket_status="RAC"

if ticket_status=="Confirmed":
    print("seat allocated sucessfully")
elif ticket_status=="RAC":
    print("partial Reservation Available" )
else:
    print("ticket is in waiting list ")

#Understanding indention python 
age=65
if age>=60:
   print("Passenger is eligible for Senior Citizenship Dsicount")

#Apply Logical Operators in Railway System 
age=65
is_ticket_confirmed=True

if age>=60 and is_ticket_confirmed == True:
       print("passenge is eligible for senior citizen Benifits ")

#Task6:Build Final Railway Tcket Validation  System 

#Create passenger Payment Details 
ticket_status="confirmed"
payment_status="paid"

#Apply Combined condition for logical Operator
if ticket_status=="confirmed" and payment_status=="paid":
    print("Ticket status is booked ")
elif ticket_status=="RAC":
    print(" partially seat available")
else:
    print("Booking Pending")

#Lab5
#Task1:Using AND operator

passenger_age = 25
ticket_confirmed=True

if passenger_age>=18 and ticket_confirmed == True:
    print("passenger Eligible for travel")

#Task2:Using OR Operator

confirmed_seat=False
rac_seat=True

if confirmed_seat==True or rac_seat==False:
   print("Reservation Available")

#Task3 Using NoT Operator

ticket_cancelled=False

if not ticket_cancelled:
    print("Ticket is active")

#Task4 Apply Reservation Rules for senior citizens

passenger_age=65
payment_completed=True

if passenger_age>=60 and payment_completed==True:
    print("senior Citizen Reservation Approved ")

#Build Ticket Confirmation System

available_seats=5
payment_status=True

if available_seats>0 and payment_status==True:
    print("Ticket Confirmed Sucessfully")
else:
    print("Reservation Failed")


#Task6:check passenger Eligiblity for Tatkal Booking 

valid_id_proof=True
booking_time_valid=True

if valid_id_proof==True and booking_time_valid==True:
       print("Tatkal Booking Is Allowed")
else:
        print("Tatkal Booking Is Not Allowed")

#Task7 Build Final Reservation Rule validation Module 

passenger_name="Rahul Sharma"
passenger_age=30
available_seats=2
payment_completed=True
ticket_cancelled=False

if(
    passenger_age>=18 and 
    available_seats>0 and
    payment_completed and
    not ticket_cancelled
):
    
    print("=============")
    print("Indian Railways Reservation ")
    print("==============")
    print("passenger Name:",passenger_name)
    print("Reservation Status:confirmed")

else:
    print("Reservation Failed")

#lab6:

#Task1: Simulate Bookings Using While Loop


total_seats = 5

while total_seats>0:
    print("Seat Booked Sucessfullly")
    print("Reamaining Seats:",total_seats-1)
    total_seats -= 1
print("All Seats Are Filed ")

#Task6:Use For Loop and Range() to Check Seat Numbers

print("Available Seat Numbers:")

for Seat in range(1,11):
    print("Seat Number",Seat)

#Task 3: Stop Booking When Seats Become Full

total_seats = 5

for booking in range(1,10):

    if booking > total_seats:
        print("No seats Available")
        break

    if booking ==3:
        print("Checking Special Reservation")   #skip 3 again took next 4th itearation then it execute print statemnet 
        continue
    pass

    print("seat",booking,"Booked Sucessfully")
    
print("------Lab7------")


#Task 1: Manipulate Ticket Information Using String Methods

passenger_name =  "Rahul Sharma"
train_name="rajdhani express"

print("original Passenger Name:",passenger_name )

print("Uppercase Name:",passenger_name.upper())

print("formatted Name:",passenger_name.strip().title())    #confusion 

print("Train Name:",train_name.upper())

updated_train =train_name.replace("rajdhani", "vande bharat")
print("updated_train:",updated_train)


#Task 2: Format Ticket Details Using String Formatting
passenger_name="priya Patel"
train_number=12951
seat_number="B6-70"
fare=1250

print(f"passenger Name:{passenger_name}")
print(f"Train Number:{train_number}")
print(f"Seat Number:{seat_number}")
print(f"Ticket_ Fare:{fare}")


#Task 3: Extract Ticket Data Using String Slicing

ticket_id = "WRB24567"

zone = ticket_id[0:2]

coach = ticket_id[2:4]

ticket_number = ticket_id[4:]

print("Ticket ID:", ticket_id)

print("Railway Zone:", zone)

print("Coach Number:", coach)

print("Ticket Number:", ticket_number)

print("----Lab8-----")

passengers=["Rahul Sharma","Priya Patel","Amit Verma"]

print("passenger Reservation List:")
print(passengers)

print("\nFirst Passenger:",passengers[0])

print("\nSecond Passenger:",passengers[1])

print("\nThird Passenger:",passengers[2])


#Task 2: Perform List Operations

passengers = ["Rahul Sharma","Priya Patel","Amit Verma"]

print(passengers)

#Using append 

passengers.append("Snehal joshi")
print(passengers)

 #Using Remove 

passengers.remove("Amit Verma")
print(passengers)

 #Using Insert 

passengers.insert(1,"Rohan mehta")
print(passengers)

#Using pop 

removed_passenger = passengers.pop(2)
print(passengers)


#Display updated List 

print("\nUpdated reservation List:")
print(passengers)


print("---lab9----")

train={
    "Train_Number":12951,
    "Train_Name":"Mumbai Rajdhani Express",
    "source":"Mumbai",
    "Destination":"Delhi",
    "Available_seats":120
}

# print("Train_Information:",train)


print("\nTrain Number:",train["Train_Number"])           
print("Train Name:",train["Train_Name"])
print("Source Station:",train["source"])
print("Destination Station:",train["Destination"])
print("Available Seats:",train["Available_seats"])


#Task 2: Access and Update Values

train={
    "Train_Number":12951,
    "Train_Name":"Mumbai Rajdhani Express",
    "Available_Seats":120
}

print(train)


print("Available Seats:", train["Available_Seats"])

train["Available_Seats"] = 95
print(train)

train.update({"platform":4})
print(train)

train.pop("platform")
print(train)

print("\nUpdated Train Record:")
print(train)

print("----Lab10----")

seats = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_seats = [seat for seat in seats if seat % 2 == 0]

print("Available Seats:")
print(seats)

print("\nEven Numbered Seats:")
print(even_seats)

trains = {
    "Rajdhani": 120,
    "Duronto": 95,
    "Garib Rath": 40,
    "Shatabdi": 60
}

# Dictionary comprehension
available_trains = {
    train: seats
    for train, seats in trains.items()
    if seats > 50
}

# Display result
print("Trains With More Than 50 Seats:")
print(available_trains)

print("----Lab11----")

#Task1-create basic Welcome function 

def welcome_message():               #define Function 
    print("=================")
    print("Indian Railways Reservation")
    print("=================")
    print("Welcome to Railway Rservation System ")

welcome_message()                    #call the function

#Task2-Create passenger Booking function 

def book_ticket(Passenger_name,train_name):    #define booking Function with arguments
    print("Passenger_Name:",Passenger_name)
    print("Train_Name:",train_name)
    print("Reservation_status : Confirmed")

book_ticket( "Rahul Sharma", "Rajdhani Express")   #call the booking function 

#Task_3 Create Fare  calculation Function 
def calculate_fare(ticket_price,passengers):      #define fare calculation function 
    total_amount = ticket_price*passengers
    return total_amount

final_fare=calculate_fare(2450,2)   
print("final_fare:",final_fare)                  #call the function 

#Task_4 Create Passenger Verification Function

def verify_passenger (age):
         if age>=18:
            return "Eligible for reservation"
         else:
             return "Not Eligible"

result = verify_passenger(25)
print(result)

#Task-5 Build Ticket Generation Function 
 
def generate_ticket(passenger_name,train_name,seat_number):     #create ticket generation function
   print("===================================")
   print(" Railway Reservation Ticket ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Seat Number :", seat_number)

generate_ticket("priya singh","shatabdi Express","B2-21")

#task6-Build Final Booking Function

def final_booking_system():               #create final booking function 

   passenger_name = "Rahul Sharma"
   train_name = "Rajdhani Express"
   seat_number = "A1-12"
   ticket_price = 2450

   print("===================================")
   print(" Indian Railways Reservation ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Seat Number :", seat_number)
   print("Ticket Price :", ticket_price)
   print("Reservation Confirmed")

   final_booking_system()                 #call the function 


print("Lab 12 ")

#Task 1: Create Function Using Default Arguments
def Reservation_Status(passenger_name,ticket_status="Confirmed"):  #define reservation function 
    print("Passenger Name:",passenger_name)
    print("Ticket_Status:",ticket_status)

Reservation_Status("Rina Roy")                    #calling Function 
Reservation_Status("Gita Prem","Waiting")

#Task 2: Use *args (Variable Length Arguments)
def passenger_booking(*passengers):
    print("passenger List:")
    for name in passengers:
        print("passenger:",name)  #function to handle multiple passenger names

passenger_booking(
    "kiya Sharma",
    "Rina Roy",
    "Aditi Barve"
    )

#Task 3: Use **kwargs (Keyword Variable Arguments)
def ticket_details(**details): 
    print("Ticket Information:")
    for key,value in details.items():
        print(key,":",value)       # function to store passenger ticket details dynamically

ticket_details(
    passenger_name="Rahul Sharma",
    train_name="Rajdhani Express",   #call the function
    Seat_Number="B1-21",
    fare=2500,
    status="confirmed")

#Task 4: Create Recursive Seat Countdown Function
def seat_countdown(seats):
   if seats == 0:
       print("All Seats Booked")     #Define recursive Function
       return
   print("Remaining Seats :", seats)
   seat_countdown(seats - 1)

   seat_countdown(5)   #Call the recursive function

   #Task 5: Create Recursive Passenger Verification Function
   def verify_passenger(passenger_number):       # recursive Verification
      if passenger_number == 0:
       print("Verification Completed")
       return
      print("Verifying Passenger :", passenger_number)
      verify_passenger(passenger_number - 1)

   verify_passenger(3)   #Call the function

#Task 6: Build Final Advanced Booking Module

def final_booking(
   train_name="Rajdhani Express",
   *seat_numbers
):
   print("===================================")
   print(" Railway Reservation ")
   print("===================================")
   print("Train Name :", train_name)
   for seat in seat_numbers:
       print("Allocated Seat :", seat)

print("------Lab13------")

#Task 1: Create Lambda Function for Fare Discount

discount_fare = lambda fare: fare - 200

print("Discounted Fare:",discount_fare(2500))

#Task 2: Apply map() Function for Fare Calculation

ticket_fares = [2500, 800, 3200, 600]

updated_fares=list(map(lambda fare:fare+100,ticket_fares))

print(updated_fares)

#Task 3: Apply filter() Function for confirmed tickets

#Create reservation status list.

reservation_status = [
   "Confirmed",
   "Waiting",
   "Confirmed",
   "RAC"]

#Apply filter() function
Confirmed_Tickets=list(filter(lambda status:status=="Confirmed",reservation_status))

print(Confirmed_Tickets)

#Task 4: Combine Passenger and Seat Data Using zip()

passengers = [
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma"]

seats = [
   "B1-21",
   "B1-22",
   "B1-23"]

#Task2:Apply zip function
reservation_data =list(zip(passengers,seats))

print(reservation_data)

#Task 5: Apply enumerate() Function

passenger_list = [
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma"]

for index,passenger in enumerate(passenger_list):
    print(index,passenger)

#Task 6: Process Data Using map() and filter()

#Create fare list

ticket_fares = [2500, 800, 3200, 600]

#Filter valid fares

valid_fares=list(filter(lambda fare:fare>1000,ticket_fares))


#Apply fare update
final_fares=list(map(lambda fare:fare+100,valid_fares))

#Task 7: Build Final Functional Reservation Module
passengers = ["Rahul", "Priya", "Amit"]
seats = ["S1", "S2", "S3"]
fares = [2500, 1800, 3200]


#Combine reservation data
reservation_data = list(zip(passengers, seats, fares))

print("===================================")
print(" Railway Reservation Report ")
print("===================================")

for index, data in enumerate(reservation_data):

   passenger, seat, fare = data

   final_fare = (lambda x: x - 100)(fare)

   print("Reservation ID :", index + 1)
   print("Passenger :", passenger)
   print("Seat :", seat)
   print("Final Fare :", final_fare)
   print("-----------------------------------")


print("-------Lab14--------")

#Task 1: Create Class and Object

#1.Create a class

class Train:

   train_name = "Rajdhani Express"
   source_station = "Mumbai"
   destination_station = "Delhi"


#Task 1: Create Class and Object

#Create a class

class Train:
 
   train_name = "Rajdhani Express"
   source_station = "Mumbai"
   destination_station = "Delhi"

#Create an Object for Class

train1=Train()

#3.Display Details 
print("Train Name :", train1.train_name)
print("Source Station :", train1.source_station)
print("Destination Station :", train1.destination_station)

#Task 2: Add Attributes and Methods

class Passenger:

    passenger_name = "Rahul Sharma"
    seat_number = "B1-21"

    def display_ticket(self):

        print( self.passenger_name,"Passenger Name :",)
        print( self.seat_number,"Seat Number :", )
        print("Reservation Confirmed")

#Create Object for Class
passenger1 = Passenger()

#Call Class Method
passenger1.display_ticket()

#Task 3: Handle Multiple Reservation Using Object

#Create Reservation class
class Reservation:

   train_name = "Shatabdi Express"

   def reservation_status(self):
     print("Reservation Confirmed")

#2.Create multiple reservation objects
ticket1 = Reservation()
ticket2 = Reservation()

#3.Access object details
print(ticket1.train_name)
ticket1.reservation_status()

print(ticket2.train_name)
ticket2.reservation_status()


#Task 4: Build Final Reservation System

#1.Create Railway Reservation class
class RailwayReservation:

   train_name = "Rajdhani Express"
   passenger_name = "Priya Singh"
   seat_number = "A1-21"
   ticket_price = 2450

   def display_ticket(self):

       print("===================================")
       print(" Railway Reservation Ticket ")
       print("===================================")
       print("Passenger Name :", self.passenger_name)
       print("Train Name :", self.train_name)
       print("Seat Number :", self.seat_number)
       print("Ticket Price :", self.ticket_price)
       print("Reservation Status : Confirmed")


#2.Create Object
ticket = RailwayReservation()

#3.Call Method
ticket.display_ticket()

print("-------Lab15-------")

#Task 1: Create Constructor

#1.Create Railway Reservation Class using Constructor

class RailwayReservation:

    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number
    ):

        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number


#
class RailwayReservation:
 
    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number
    ):
 
        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number

#Create reservation object

ticket1 = RailwayReservation(
    "Rahul Sharma",
    "Rajdhani Express",
    "A1-21")

#Display reservation details

print(ticket1.passenger_name)
print(ticket1.train_name)
print(ticket1.seat_number)


print(ticket1.passenger_name)
print(ticket1.train_name)
print(ticket1.seat_number)

#Task 2: Handle Multiple Reservation Object

#1.Create Reservation Class

class Reservation:

    def __init__(
        self,
        passenger_name,
        seat_number
    ):

     self.passenger_name=passenger_name
     self. seat_number= seat_number
    
    def display_ticket(self):

        print("passenger:",self.passenger_name)
        print("seat_number:",self.seat_number)
        print("-----------------------------")


class Reservation:
 
    def __init__(
        self,
        passenger_name,
        seat_number
    ):
 
        self.passenger_name = passenger_name
        self.seat_number = seat_number
 
    def display_ticket(self):
 
        print("Passenger :", self.passenger_name)
        print("Seat Number :", self.seat_number)
        print("-----------------------------------")

#2.Create multiple reservation objects

ticket1 = Reservation(
    "Rahul Sharma",
    "B1-21")

ticket2 = Reservation(
    "Priya Singh",
    "B1-22")

ticket3 = Reservation(
    "Amit Verma",
    "B1-23")

#Task3:Display Resrevation Details 
ticket1.display_ticket()
ticket2.display_ticket()
ticket3.display_ticket()


ticket1.display_ticket()
ticket2.display_ticket()
ticket3.display_ticket()

#Task 3: Build Final System & Use Destructor
#Create Reservation  Resrevation Class

class RailwayReservation:

    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number,
        ticket_price):

        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number
        self.ticket_price = ticket_price
        print("Reservation Created Successfully")

    def display_ticket(self):

        print("===================================")
        print(" Railway Reservation Ticket ")
        print("===================================")
        print("Passenger Name :", self.passenger_name)
        print("Train Name :", self.train_name)
        print("Seat Number :", self.seat_number)
        print("Ticket Price :", self.ticket_price)

def __del__(self):
        print("Reservation Cancelled")

#2.Create Object       
        
ticket1 = RailwayReservation(
    "Neha Kapoor",
    "Rajdhani Express",
    "A1-25",
    2450)

#3.Display Reservation Ticket 
ticket1.display_ticket()

#4.Delete Reservation Object
del ticket1

print("-------Lab16-------")

# Task 1: Validate PNR Number Format

import re

def validate_pnr(pnr):
    pattern = r'^\d{8}$'
    if re.fullmatch(pattern, pnr):
        print("Valid PNR :", pnr)
    else:
        print("Invalid PNR :", pnr)

# Test with sample PNR
validate_pnr("43821756")   # Valid
validate_pnr("6793452")    # Invalid - only 7 digits
validate_pnr("8120AB63")   # Invalid - contains letters
validate_pnr("81204763")   # Valid

# Task 2: Validate Seat Number Format


# Write Seat Validator function

import re

def validate_seat(seat):
    pattern = r'^[A-Z][0-9]{1,2}$'
    if re.fullmatch(pattern, seat):
        print("Valid Seat Number :", seat)
    else:
        print("Invalid Seat Number :", seat)


# Test with seat numbers   

validate_seat("B4")    # Valid
validate_seat("A12")   # Valid
validate_seat("D23")   # Valid
validate_seat("b4")    # Invalid - lowercase letter
validate_seat("23B")   # Invalid - wrong order
validate_seat("A")     # Invalid - missing digit     

#Task 3: Extract Train Numbers from Text

#Write a function to extract all train numbers

import re

def extract_train_numbers(text):
    pattern = r'\b[0-9]{4,5}\b'
    results = re.findall(pattern, text)
    print("Train Numbers Found :", results)
    return results


# Test with a block of raw text similar to what a data entry log might contain.

text = """
Booking confirmed for train 12951 Mumbai Rajdhani Express.
Passenger on train 12301 from Howrah to Delhi.
Train 12657 Bangalore Mail is on waitlist.
Coach number 4 berth 21 is assigned.
Train 19019 Dehradun Express departs at 06:20.
"""

extract_train_numbers(text)


#Task 4: Build Final Ticket Validator

#Combine all patterns into one complete ticket validator class

import re

class TicketValidator:

    def __init__(self, pnr, train_no, seat, fare):
        self.pnr      = pnr
        self.train_no = train_no
        self.seat     = seat
        self.fare     = fare

    def validate(self):
        print("=" * 40)
        print("   IndRail Ticket Validation Report")
        print("=" * 40)

        # Validate PNR - exactly 8 digits
        if re.fullmatch(r'[0-9]{8}', self.pnr):
            print("PNR      :", self.pnr, "-> VALID")
        else:
            print("PNR      :", self.pnr, "-> INVALID")

        # Validate Train Number - 4 or 5 digits
        if re.fullmatch(r'[0-9]{4,5}', self.train_no):
            print("Train No :", self.train_no, "-> VALID")
        else:
            print("Train No :", self.train_no, "-> INVALID")

#Create ticket Objects

ticket1 = TicketValidator("43821756", "12951", "B4",  "880")
ticket2 = TicketValidator("6793452",  "1230X", "b12", "XX")

ticket1.validate()
ticket2.validate()

#Add Exception Handling for fare validation

try:
    fare_amount = int(ticket1.fare)
    print("Ticket 1 Fare Conversion : SUCCESS")
except ValueError:
    print("Ticket 1 Fare Conversion : FAILED")

try:
    fare_amount = int(ticket2.fare)
    print("Ticket 2 Fare Conversion : SUCCESS")
except ValueError:
    print("Ticket 2 Fare Conversion : FAILED")

print("------Lab17-------")


#Task 1: Fetch the Web Page

# =====================================================
# TASK 1: FETCH RAILWAY BOOKING WEBSITE
# =====================================================

import requests
from bs4 import BeautifulSoup
import csv

url = "https://contentitvedant.github.io/Railway_Booking/index.html"

response = requests.get(url, timeout=15)

print("Status Code:", response.status_code)
print("Page Fetched Successfully")


# =====================================================
# TASK 2: EXTRACT ALL TRAIN NUMBERS
# =====================================================

url = "https://contentitvedant.github.io/Railway_Booking/trains.html"

response = requests.get(url, timeout=15)
soup = BeautifulSoup(response.text, "html.parser")

train_numbers = soup.find_all(class_="train-number")

print("\nTrain Numbers on IndRail:")
print("=" * 30)

for item in train_numbers:
    print(item.get_text(strip=True))


# =====================================================
# TASK 3: EXTRACT FULL TRAIN SCHEDULE AS A TABLE
# =====================================================

table = soup.find(id="train-schedule-table")
rows = table.find("tbody").find_all("tr")

print("\nTrain Schedule:")
print("=" * 60)

for row in rows:
    cells = row.find_all("td")

    train_no = cells[0].get_text(strip=True)
    train_name = cells[1].get_text(strip=True)
    from_stn = cells[2].get_text(strip=True)
    to_stn = cells[3].get_text(strip=True)
    departure = cells[4].get_text(strip=True)
    arrival = cells[5].get_text(strip=True)
    duration = cells[6].get_text(strip=True)

    print(train_no, "|", train_name)
    print("From:", from_stn, "-> To:", to_stn)
    print("Departure:", departure,
          "| Arrival:", arrival,
          "| Duration:", duration)

    print("-" * 60)


# =====================================================
# TASK 4 AND TASK 5: RAILWAY DATA SCRAPER CLASS
# =====================================================

class RailwayScraper:

    def __init__(self):
        self.base_url = "https://contentitvedant.github.io/Railway_Booking/"

    # Fetch website and create BeautifulSoup object
    def get_soup(self, page):

        url = self.base_url + page

        response = requests.get(url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        print("Fetched:", url, "| Status:", response.status_code)

        return soup

    # Extract train schedule
    def get_train_schedule(self):

        soup = self.get_soup("trains.html")

        table = soup.find(id="train-schedule-table")
        rows = table.find("tbody").find_all("tr")

        trains = []

        for row in rows:

            cells = row.find_all("td")

            trains.append({
                "train_no": cells[0].get_text(strip=True),
                "train_name": cells[1].get_text(strip=True),
                "from": cells[2].get_text(strip=True),
                "to": cells[3].get_text(strip=True),
                "departure": cells[4].get_text(strip=True),
                "arrival": cells[5].get_text(strip=True),
                "duration": cells[6].get_text(strip=True)
            })

        return trains

    # Extract passenger records
    def get_passengers(self):

        soup = self.get_soup("passengers.html")

        table = soup.find(id="passenger-records-table")
        rows = table.find("tbody").find_all("tr")

        passengers = []

        for row in rows:

            passengers.append({
                "pnr": row["data-pnr"],
                "name": row.find(class_="passenger-name").get_text(strip=True),
                "date": row.find(class_="journey-date").get_text(strip=True),
                "class": row.find(class_="travel-class").get_text(strip=True),
                "seat": row.find(class_="seat-number").get_text(strip=True),
                "fare": row.find(class_="fare").get_text(strip=True)
            })

        return passengers

    # Extract seat availability
    def get_seat_availability(self):

        soup = self.get_soup("seat-availability.html")

        table = soup.find(id="seat-availability-table")
        rows = table.find("tbody").find_all("tr")

        available = []

        for row in rows:

            available.append({
                "train_no": row["data-train"],
                "train_name": row.find(class_="train-name").get_text(strip=True),
                "seats_sl": row.find(class_="seats-sl").get_text(strip=True),
                "seats_3a": row.find(class_="seats-3a").get_text(strip=True),
                "seats_2a": row.find(class_="seats-2a").get_text(strip=True),
                "seats_1a": row.find(class_="seats-1a").get_text(strip=True)
            })

        return available


# =====================================================
# TASK 6: CREATE OBJECT AND CALL ALL THREE METHODS
# =====================================================

scraper = RailwayScraper()

# Store returned data in variables
trains = scraper.get_train_schedule()
passengers = scraper.get_passengers()
seats = scraper.get_seat_availability()


# Display train schedule
print("\n--- TRAIN SCHEDULE ---")

for train in trains:

    print(
        train["train_no"], "|",
        train["train_name"], "|",
        train["from"], "->", train["to"], "|",
        train["duration"]
    )


# Display passenger records
print("\n--- PASSENGER RECORDS ---")

for passenger in passengers:

    print(
        "PNR:", passenger["pnr"], "|",
        "Name:", passenger["name"], "|",
        "Class:", passenger["class"], "|",
        "Seat:", passenger["seat"]
    )


# Display seat availability
print("\n--- SEAT AVAILABILITY ---")

for seat in seats:

    print(
        "Train", seat["train_no"], "-",
        seat["train_name"], "|",
        "SL:", seat["seats_sl"], "|",
        "3A:", seat["seats_3a"], "|",
        "2A:", seat["seats_2a"], "|",
        "1A:", seat["seats_1a"]
    )


# =====================================================
# TASK 7: STORE SCRAPED RAILWAY DATA IN TXT FILE
# =====================================================

with open("train_schedule.txt", "w", encoding="utf-8") as file:

    for t in trains:

        file.write(
            t["train_no"] + " - " +
            t["train_name"] + "\n"
        )

print("\nTrain schedule saved successfully.")


# =====================================================
# READ STORED TRAIN SCHEDULE FROM TXT FILE
# =====================================================

with open("train_schedule.txt", "r", encoding="utf-8") as file:

    print("\nStored Train Schedule")
    print("=" * 40)

    print(file.read())


# =====================================================
# STORE RAILWAY DATA IN CSV FORMAT
# =====================================================

with open("train_schedule.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Train Number",
        "Train Name",
        "From",
        "To",
        "Departure",
        "Arrival",
        "Duration"
    ])

    for t in trains:

        writer.writerow([
            t["train_no"],
            t["train_name"],
            t["from"],
            t["to"],
            t["departure"],
            t["arrival"],
            t["duration"]
        ])

print("\nCSV file created successfully.")

# =====================================================
# PROGRAM COMPLETED
# =====================================================

print("\nRailway Data Scraping Completed Successfully!")


print("-----Lab18---------")


import re


# =====================================================
# TASK 1: CREATE RAILWAY RESERVATION SYSTEM CLASS
# =====================================================

class RailwayReservationSystem:

    def __init__(self):

        self.train_name = "Rajdhani Express"
        self.available_seats = 5
        self.passengers = []
        self.allocated_seats = []


    # =================================================
    # TASK 2: IMPLEMENT PASSENGER BOOKING MODULE
    # =================================================

    def book_ticket(self, name, pnr, seat, fare):

        # Check PNR and Seat Validation
        if not self.validate_ticket(pnr, seat):
            print("Invalid PNR or Seat Number!")
            return

        # Check Duplicate PNR
        for passenger in self.passengers:

            if passenger["pnr"] == pnr:
                print("PNR already exists!")
                return

        # Check Duplicate Seat
        if seat in self.allocated_seats:
            print("Seat already booked!")
            return

        # Check Seat Availability
        if self.available_seats <= 0:
            print("No Seats Available!")
            return

        # Create Passenger Record
        passenger = {

            "name": name,
            "pnr": pnr,
            "seat": seat,
            "fare": fare

        }

        self.passengers.append(passenger)

        self.allocated_seats.append(seat)

        self.available_seats -= 1

        print("Ticket Booked Successfully!")


    # =================================================
    # TASK 3: IMPLEMENT TICKET VALIDATION MODULE
    # =================================================

    def validate_ticket(self, pnr, seat):

        pnr_pattern = r'^\d{8}$'

        seat_pattern = r'^[A-Z][0-9]{1,2}$'

        pnr_valid = re.fullmatch(pnr_pattern, pnr)

        seat_valid = re.fullmatch(seat_pattern, seat)

        if pnr_valid and seat_valid:

            return True

        else:

            return False


    # =================================================
    # TASK 4: IMPLEMENT SEAT ALLOCATION SYSTEM
    # =================================================

    def allocate_seat(self):

        if self.available_seats > 0:

            seat_number = len(self.allocated_seats) + 1

            seat = "A" + str(seat_number)

            self.allocated_seats.append(seat)

            self.available_seats -= 1

            return seat

        else:

            return "No Seats Available"


    # =================================================
    # TASK 5: GENERATE FINAL RESERVATION REPORT
    # =================================================

    def reservation_report(self):

        print("\n")
        print("=" * 45)

        print("       RAILWAY RESERVATION REPORT")

        print("=" * 45)

        print("Train Name :", self.train_name)

        for passenger in self.passengers:

            print("-" * 45)

            print("Passenger :", passenger["name"])

            print("PNR       :", passenger["pnr"])

            print("Seat      :", passenger["seat"])

            print("Fare      :", passenger["fare"])

        print("=" * 45)

        print("\nBooking Summary")

        print("-" * 30)

        print(
            "Total Passengers :",
            len(self.passengers)
        )

        print(
            "Available Seats :",
            self.available_seats
        )

        if self.available_seats > 0:

            print("Reservation Status : Open")

        else:

            print("Reservation Status : Full")


# =====================================================
# CREATE OBJECT
# =====================================================

system = RailwayReservationSystem()


# =====================================================
# TASK 2: ADD PASSENGER BOOKINGS
# =====================================================

system.book_ticket(
    "Rahul Sharma",
    "43821756",
    "A1",
    1200
)

system.book_ticket(
    "Priya Singh",
    "67934521",
    "A2",
    1200
)


# Display Passenger Records

print("\nPassenger Records")

print(system.passengers)


# =====================================================
# TASK 3: VALIDATE THE TICKETS
# =====================================================

print("\nTicket Validation")

for passenger in system.passengers:

    result = system.validate_ticket(
        passenger["pnr"],
        passenger["seat"]
    )

    print(
        passenger["name"],
        "-",
        result
    )


# =====================================================
# TASK 4: CHECK SEAT ALLOCATION
# =====================================================

print("\nSeat Allocation")

for passenger in system.passengers:

    print(
        passenger["name"],
        "-",
        passenger["seat"]
    )


# Check Available Seats

print(
    "\nAvailable Seats :",
    system.available_seats
)


# =====================================================
# TASK 5: GENERATE FINAL RESERVATION REPORT
# =====================================================

system.reservation_report()


# =====================================================
# PROGRAM COMPLETED
# =====================================================

print("\nRailway Reservation System Completed Successfully!")

