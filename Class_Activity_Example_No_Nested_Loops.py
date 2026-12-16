#this is an example of the dangers of coding without planning
#This code is technically functional, but, in a larger scale this approach would be very labor intensive
'''Characters = {
    "Senda Bear": {
        "Is the character human?": "no",
        "Is the character in an animated series?": "no",
        "Does the character have an animal in their name?": "yes"
    },
    "Scooby-Doo": {
        "Is the character human?": "no",
        "Is the character in an animated series?": "yes",
        "Does the character have an animal in their name?": "no"
    },
    "Batman": {
        "Is the character human?": "yes",
        "Is the character in an animated series?": "yes",
        "Does the character have an animal in their name?": "yes"
    }
}'''

while True:
    start = input("Do you want to play: " )
    
        
    if start == "no":
        break
    
    if start == "yes":
        
        human= input("Is the charecter human? :")
        if human == "yes":
            print("your charecter is Batman!")
        
        
        animated = input("Is the charecter in an animated series?: ")
            
        
        animal = input("Does the charecter have an animal in their name?: ")
            
                            
        if human == "no" and animated == "no" and animal == "yes":
            print("your charecter is Senda Bear!")
                
        elif human == "no" and animated == "yes" and animal == "no":
            print("your charecter is Scooby-Do!")
                    
        elif human == "yes" and animated == "yes" and animal == "yes":
            print("your charecter is Batman!")
                
        else:
            print("You're thinking of a charecter I don't know!")
                    
                
            
        
    
        
