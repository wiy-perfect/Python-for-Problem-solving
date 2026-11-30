# Airport check-in and boarding management system

# feature 1 (check-in passenger)
# requirement:
# repeatedly display menu
# record name, passport number, nationality,age, destination, ticket class(economy,business,
#  first-class),number of bags

def generate_boarding_pass(base_number):
   # given a boarding pass number has the format say BP######
   prefix= base_number[:2] #storing string part ("BP") as prefix
   next_number= int(base_number[2:]) + 1 #incrementing integer part
   return f"{prefix}{next_number:06d}"


# variables to store statistics data (used in features 2 and 3)
current_pass= "BP201000"
passengers_checked_in= 0
total_bags= 0
total_baggage_weight= 0
total_extra_charges= 0
passengers_not_eligible= 0
class_counts= {"Economy": 0, "Business": 0, "First Class": 0}
destination_counts= {}

while True:
   print("="*20 +" KOTOKA AIRPORT CHECK-IN SYSTEM "+"="*20)

   print("1. Check In Passenger \n2. View Daily Statistics \n3. View Flight Summary \n4. Close Check-in")

   try:
      user_choice=int(input("Enter a number: ").strip())
      if user_choice not in range(1,5):
         print("Number must be between 1 and 4.")
         continue
   except ValueError:
      print("Invalid input! You  must enter a number")
      continue

   #feature 1:
   if user_choice == 1:
      passenger_name= input("Enter your full name: ").strip().title()
      passport_number= input("Enter your passport number: ").strip()
      nationality= input("What is your nationality? ").strip()
      try:
         age= int(input("Enter your age: ").strip())
      except ValueError:
         print("Invalid! Age must be a number.")
         continue
      destination= input("Enter your destination: ").strip().title()

      try:
        ticket_class= int(input("Choose a class: 1. Economy  2. Business  3. First Class: "))
      except ValueError:
         print("Invalid! Input must be a number(1-3)")
         continue
      if ticket_class not in range(1,4):
         print("Number must be between 1 and 3!")
         continue
      if ticket_class ==1:
         ticket_class= "Economy"
      elif ticket_class ==2:
         ticket_class= "Business"
      else:
         ticket_class= "First Class"

     #Input check
      try:
        number_of_bags= int(input("How many bags are you carrying?(0-25) ")) #improvising boundaries to restrict user input

        if number_of_bags <0:
           print("Number must be 0 or more!")
           continue
        elif number_of_bags >25:
           print("Number exceeds maximum number of bags! Enter a lower number.")
           continue

        bag_weights= [] #storing bag weights as a list so each weight can be accessed in order of entry via index
        for i in range(1,number_of_bags+1):
         weight= float(input(f"Enter weight of Bag{i} (kg): "))
         bag_weights.append(weight)

      except ValueError:
         print("Invalid input! Enter a valid number.")
         continue


      #bag checks (economy allowance is 23kg per bag, GHS 30 per extra kg)
      total_bag_price= 0
      if ticket_class == "Economy":
         for bag_number, weight in enumerate(bag_weights, start=1):
            if weight > 23:
               extra= weight - 23
               total_bag_price+= (extra *30)
               print(f"Bag{bag_number} exceeds the allowable limit.")
               print(f"Allowed: 23kg \nBag: {weight}kg \nExtra: {extra}kg \nCharge= GHS {extra*30:.2f}")

       # Passenger Eligibility
      reasons= [] #collecting every failed requirement
      if not passport_number:
         reasons.append("Passport number not provided")
      if age <= 0:
         reasons.append("Age must be greater than 0")
      if not destination:
         reasons.append("No valid destination entered")
      eligibility= "YES" if not reasons else "NO"

      #Security Screening
      if number_of_bags > 5:
        security_check="Security Inspection required (more than 5 bags)"
      else:
        security_check= "Bag count check passed."

      if any(weight > 50 for weight in bag_weights):
         security_status="Manual Security Inspection Required."
      else:
         security_status="Security Checks passed"

      #boarding group
      # using match case for simplicity
      match ticket_class:
         case "First Class":
            boarding_group="Priority 1"
         case "Business":
            boarding_group= "Priority 2"
         case "Economy":
            boarding_group= "Priority 3"
         case _:
            boarding_group= None

      current_pass= generate_boarding_pass(current_pass)

      # updating statistics
      passengers_checked_in += 1
      total_bags += number_of_bags
      total_baggage_weight += sum(bag_weights)
      total_extra_charges += total_bag_price
      class_counts[ticket_class] += 1
      destination_counts[destination]= destination_counts.get(destination, 0) + 1
      if eligibility == "NO":
         passengers_not_eligible += 1

       # passenger summary
      print("="*20+"\nPassenger Successfully Checked In\n"+"="*20)
      print(f"Name: {passenger_name}")
      print(f"Passport Number: {passport_number}")
      print(f"Nationality: {nationality}")
      print(f"Destination: {destination}")
      print(f"Ticket Class: {ticket_class} \nBoarding group: {boarding_group}")
      print(f"Boarding Pass Number: {current_pass}")
      print(f"Number of Bags: {number_of_bags}")
      print(f"Total Baggage Weight: {sum(bag_weights)}kg")
      print(f"Extra Baggage Charges: GHS {total_bag_price:.2f}")
      print(f"Security Status: {security_status} \n{security_check}")
      print(f"Eligible to Board: {eligibility}")
      if eligibility=="NO":
        print("Reason: ")
        for reason in reasons:
           print(f"- {reason}")
      print("="*20)

   #feature 2:
   elif user_choice == 2:
      print("="*20+"\nDAILY STATISTICS\n"+"="*20)
      print(f"Passengers checked in: {passengers_checked_in}")
      print(f"Passengers not eligible to board: {passengers_not_eligible}")
      print(f"Total bags: {total_bags}")
      print(f"Total baggage weight: {total_baggage_weight}kg")
      print(f"Extra baggage charges collected: GHS {total_extra_charges:.2f}")

   #feature 3:
   elif user_choice == 3:
      print("="*20+"\nFLIGHT SUMMARY\n"+"="*20)
      for ticket_class, count in class_counts.items():
         print(f"{ticket_class}: {count} passenger(s)")
      if destination_counts:
         print("Passengers per destination:")
         for destination, count in destination_counts.items():
            print(f"- {destination}: {count}")

   #feature 4:
   else:
      print("Check-in closed. Goodbye!")
      break
