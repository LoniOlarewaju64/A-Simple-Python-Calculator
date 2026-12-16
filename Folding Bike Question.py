# This code will feature an if or else statment. Just a simple yes or no question:


user_answer = input("Do you have a folding bicycle?")

if user_answer == "yes":
    print("Amazing! You can travel on the London Underground with zero restrictions!")

elif user_answer == "no":
    print("If you don't have one, travelling off peak is recommended.")

else: 
    print("Invalid answer, please try again.")