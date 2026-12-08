"""
Name: Hannah Sanders
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

# given list, do not modify directly

words = ["ADJECTIVE1","NOUN1","ADJECTIVE2","NOUN2","ADJECTIVE3","NOUN3",
         "ADJECTIVE4","ADVERB", "VERB1", "PROPERNOUN", "VERB2", "ADJECTIVE6"," ADJECTIVE7", "NOUN4"]
# initialized with parts of speech

#Your story:
"""Today I went to the [ADJECTIVE1] mall. I needed to buy a [NOUN1] and a [ADJECTIVE2] [NOUN2] there.
To get to the mall I first got on the [ADJECTIVE3] PVTA. I usually take the [NOUN3], but the PVTA is so much
more [ADJECTIVE4]. I almost missed the bus but I [ADVERB] [VERB1] and made it in the
nick of time. On the bus I sat next to [PROPERNOUN]. I couldn't belive it! To pass the time we [VERB2] together
and had an [ADJECTIVE6] time! When I got to the mall all the stores were closed.
I was so [ADJECTIVE7] but then found a [NOUN4] on the ground and felt much better!"""
    
# Task 1:
#  Complete the function "get_words" below:
def get_words():
    """ add your string
    """

    words[0]= input("give me an adjective: ")
    words[1]= input("give me a noun: ")
    words[2]= input("give me an adjective: ")
    words[3]= input("give me a noun: ")
    words[4]= input("give me an adjective: ")
    words[5]= input("give me a noun: ")
    words[6]= input("give me an adjective: ")
    words[7]= input("give me an adverb: ")
    words[8]= input("give me a past tense verb: ")
    words[9]= input("give me a proper noun: ")
    words[10]= input("give me a past tense verb: ")
    words[11]= input("give me an adjective: ")
    words[12]= input("give me an adjective: ")
    words[13]= input("give me a noun: ")
    print(words)

# Task 2:
#  Complete the function "check_if_nums" below:
def check_if_nums(words):
    """ add your string
    """
    for word in words:
        for char in word:
            if char.isdigit() == True:
                print("error, digit in word")
                main()
            
            
        
            
#Task 3:
#  Complete the function "capitalize_correct" below:
def capitalize_correct(words):
     """ add your string
    """
     for value in range(0,13):
         index= value
         if value == 9:
             words[index]= words[index].title
         else:
             words[index]= words[index].lower()  
     return words
         
#Task 4:
#  Complete the function "print_all" below:
def print_all():
     """ add your string
    """
     txt= f"""Today I went to the {words[0]} mall. I needed to buy a {words[1]} and a {words[2]} {words[3]} there.
To get to the mall I first got on the {words[4]} PVTA. I usually take the {words[5]}, but the PVTA is so much more
{words[6]}. I almost missed the bus but I {words[7]} {words[8]} and made it in the
nick of time. On the bus I sat next to {words[9]}. I couldnt belive it! To pass the time we {words[10]} together
and had an {words[11]} time! When I got to the mall all the stores were closed.
I was so {words[12]} but then found a {words[13]} on the ground and felt much better!"""
     print(txt)
   
    


# ---------------------------------------
# Do not modify anything below this line
# ---------------------------------------


# Do not modify this function
def main ():
    get_words()
    check_if_nums(words)
    capitalize_correct(words)
    print_all()
    

# Do not modify these two lines
if __name__ == "__main__":
    main()


