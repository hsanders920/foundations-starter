
# Homework Assignment: Strings

**Due: As listed on course schedule**

*Note: This Homework Assignment  should be completed individually.*


# Objective
The theme of this homework is to create a “mad-libs” style game.

In this homework we are going to use string methods to place user inputs in a mad-libs prompt. 
The mad-libs prompt will be given to you in the assignment. You will have to complete a series of functions to get the words, check to see if there are no numbers, and capitalize and reformat user inputs using string methods to print out the user’s completed mad libs.

For this homework you need to complete three tasks:

1) Make the `get_words` function
   This function asks for the user to input the required words for the game.
   In this function, you should store the inputs in given list by overwriting the strings already stored.
2) Make the `check_if_nums` function with input checking for the requested option
   In this function you should go through each of the user inputted words and check to see whether any character of the word contain any numbers. Since the game only wants letter characters, you will have to check whether the user input is correct. If there are any numbers, your program should print out "Error: Non-letter character in word. Try again!" and restart the program from the beginning, asking for each word over again.
3) Make the `capitalize_correct` function with input checking for the requested option.
   In this function, you should make sure that each character in the user input is lower case, except for the first letter for the input that is a proper noun.
4) Make the ‘print_all’ function
   In this function you should rewrite the Madlibs story written up top inserting the user inputs in the proper places. NOTE you should not simply type what the user inputted but call it from the list, treating the user input as a variable that can be anything.

*Make sure to remove pass from each function before starting work*

Objectives:
1) Students will be able to use string functions to modify strings
2) Students will be able to overwrite lists and will understand how to work with data stored in a list
3) Students will understand how to print strings using f strings
   
So you understand what we are shooting for, an example run looks like this:

Give me an adjective: pretty
Give me a noun: pillow
Give me an adjective: purple
Give me a noun: book
Give me an adjective: fuzzy
Give me a noun: cactus
Give me an adjective:stinky
Give me an adverb: stickily
Give me a verb: leapt
Give me a proper noun: president sarah
Give me a verb: swam
Give me an adjective: icky
Give me an adjective: Serendipitous
Give me a noun: New York

Your MadLibs: Today I went to the pretty mall. I needed to buy a pillow and a purple book there.
To get to the mall I first got on the fuzzy PVTA. I usually take the cactus, but the PVTA is so much stinkier. I almost missed the bus but I stickily leapt and made it in the nick of time. On the bus I sat next to President Sarah. I couldn't believe it! To pass the time we swam together
and had an icky time! When I got to the mall all the stores were closed.
I was so serendipitous but then found a new york on the ground and felt much better!

Give me an adjective: pretty
Give me a noun: pillow
Give me an adjective: purple
Give me a noun: book
Give me an adjective: fuzzy
Give me a noun: CACTUS
Give me an adjective:stinky
Give me an adverb: stickily
Give me a verb: LEapT
Give me a proper noun: president sarah
Give me a verb: swam
Give me an adjective: icky
Give me an adjective: Serendipitous
Give me a noun: New York

Your MadLibs: Today I went to the pretty mall. I needed to buy a pillow and a purple book there.
To get to the mall I first got on the fuzzy PVTA. I usually take the cactus, but the PVTA is so much stinkier. I almost missed the bus but I stickily leapt and made it in the nick of time. On the bus I sat next to President Sarah. I couldn't believe it! To pass the time we swam together
and had an icky time! When I got to the mall all the stores were closed.
I was so serendipitous but then found a new york on the ground and felt much better!


Give me an adjective: pretty
Give me a noun: pillow
Give me an adjective: purple
Give me a noun: book
Give me an adjective: fuzz3
Give me a noun: CACTUS
Give me an adjective:stinky
Give me an adverb: stickily
Give me a verb: LEapT
Give me a proper noun: president sarah
Give me a verb: swam
Give me an adjective: icky
Give me an adjective: Serendipitous
Give me a noun: New York

Error: Non-letter character in word. Try again!



# Grading

## Grading criteria:

The submission:

* runs without syntax errors (or -50%)
* adds a few small but informative comments (or -5%)
* adds a DocString to each function (or -5%)

### Operations

The program:

  * Passes all 14 tests (or lose ~7% per missed test).

Note: before submitting, you should check all the boxes that you actually completed like this:

  - [x] this is a checked box

The submission (check boxes after you complete each step):

  - [ ] you added your name to the top comments of the python file
  - [ ] runs without syntax errors (or -50%)
  - [ ] adds a few small but informative comments (or -5%)
  - [ ] adds docstrings to each function (or -5%)
  - [ ] Passes all tests (or lose points per missed test). If you do not pass all tests, do not check this box
  - [ ] You checked the correct boxes


## Submitting

Submit to Gradescope before the due date/time.


