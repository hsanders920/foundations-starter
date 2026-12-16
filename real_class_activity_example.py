'''Characters = {
    "Senda Bear": {
        "Is the character human?": "no",
        "Is the character in an animated series?": "no",
        "Does the character have an animal in their name?": "yes"
    },
    "Mickey Mouse": {
        "Is the character human?": "no",
        "Is the character in an animated series?": "yes",
        "Does the character have an animal in their name?": "no"
    },
    "Batman": {
        "Is the character human?": "yes",
        "Is the character in an animated series?": "yes",
        "Does the character have an animal in their name?": "yes"
        
     },
      "Bart Simson": {
        "Is the character human?": "yes",
        "Is the character in an animated series?": "yes",
        "Does the character have an animal in their name?": "no"
        
        
        },
      "Bluey": {
        "Is the character human?": "no",
        "Is the character in an animated series?": "yes",
        "Does the character have an animal in their name?": "no"
    
    }
}'''

while True:
    
        human= input("Is the charecter human? :")
        if human == "yes":
             animal = input("Does the charecter have an animal in their name?: ")
             if animal == "yes":
                 print("Your charecter is Batman!")
             else:
                 print("Your charecter is Bart Simson")
                
        
        else:
            animated = input("Is the charecter in an animated series?: ")
            if animated == "no":
                print("your charecter is Senda Bear!")
            else:
                animal = input("Does the charecter have an animal in their name?: ")
                if animal == "yes":
                    print("your charecter is Mickey Mouse!")
                else:
                    print("your charecter is Bluey!")
                
        
            
        
        
                    
                
            
        
    
        

