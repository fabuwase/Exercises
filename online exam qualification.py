tuition_fee= input("Have you paid the tuition fee: yes/no")
registered= input("Are you registered: yes/no")
if tuition_fee == "yes" and registered == "yes":
    print("Cleared for exam")
elif tuition_fee == "no" and registered == "yes":
    print("Not cleared for exam")
else:
    print("Not allowed to come to school")
    