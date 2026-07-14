# UAT Assignment Final Project OOP:
# Interactive Fiction OOP Application:

# Import the OS module:
# After importing, it provides functions for creating and removing a directory.
# In this case, it is being used for File I/O.

import os

# Import the System Object:
# After importing it you can call the sys.exit() method to stop the program.

import sys

# Import Third-Party Package:

import pyjokes


# Function(s):

# Python defines a function utilizing the def keyword.
def end():
    print("You figured it out!")
    print("The void is NaN The Programmer speaking to you from outside of his program.")
    print("But this is not the end of the story.")
    print("To be continued...")


# Create a class named Start:

class Start:
    # Class Definition:

    # class definitions cannot be empty, to avoid an error, use the pass statement.
    # __init__() Function is always executed when class is initiated.
    # Use this function to assign values to object properties, or any other operation necessary when object is created.
    def __init__(self):
        pass

    # Object Methods:

    def start(self):
        print("\tInstructions:\n")
        print("\tThis is an interactive fiction application, follow the instructions on the console when prompted.\n")
        print("Press the 'ENTER' key when ready...")
        # os.system("pause") method pauses the program until the user presses a key to advance the program.
        # This method only works in the Windows OS.
        os.system("pause")
        print("\tInteractive Application:\n")
        print("\tThe Programmer & The Var:\n")
        print("The Programmer returns to the Var,")
        print("this time only to discover that the program has been rewritten by an unknown program/programmer.")
        print("...\n")
        print("Who are you? Identify yourself!!!\n")

        username = input("Please enter your name:")

        print("Hello! " + username)
        print("I do not know you. ")
        print("You are not part of this program.")
        print("Why are you here?\n")

        print("\tPlease make a selection:\n")
        print("1. I am " + username + " The Programmer, I'm here to return to the Var.")
        print("2. How is it that you do not recognize your creator?")
        mission = input()
        if mission == "1":
            print("I do not know you, The Programmer is not " + username + " !")
            print("I will allow you access to the Var, if you would like to see for your self?")
            print("\tPlease make a selection:\n")
            userchoices = input("\t Would you like to return to the Var? Y or N?\n")
            if userchoices == "Y" or userchoices == "y" or userchoices == "Yes" or userchoices == "yes":
                print("Very well, " + username + ", you may return to The Var.")
                self.var()
            elif userchoices == "N" or userchoices == "n" or userchoices == "No" or userchoices == "no":
                print("Then you have no purpose for entering this program!")
                # sys.exit() method to stop the program:
                sys.exit()
            else:
                print("Yes or No Question! Please enter a valid answer!")
        elif mission == "2":
            print("\nMy creator? The one who created me is here...in the Var.\n")
            self.start()
            # Python accepts function recursion, which is when a function calls itself.
            # This is a function creating a loop through itself until a certain condition is met.
            # The condition is part of the function.
        else:
            print("Invalid selection! Please make a valid selection.")
            self.start()

    # Python defines a function utilizing the def keyword.

    def var(self):
        print("\tThe Var:")
        print("\nThe Programmer returns to the Var...")
        print("But...")
        print("The Var is a void of whitespace.")
        print("What will you do?\n")
        print("1. Attempt to find the edge of the void.")
        print("2. Yell out into the void.")
        decision = input()
        self.decision_handler(decision)

    # Arguments are specified after the function name in the parentheses.
    # Can add as many arguments as needed, as long as they are comma separated.
    # This is the information that is passed into the function as arguments.
    # Technically speaking,
    # it is the function's parameter(s) that is accepting an argument(s) that is being passed into it.
    # A parameter is a variable.
    # An argument is the value that is sent to the function when it is called.
    # A function must be called with the correct number of arguments specified in the function's parameter list.
    def decision_handler(self, user_decision):
        if user_decision == "1":
            print("\nYou attempted to find the edge of the void...")
            print("There is no edge...\n")
            print("It is infinite.\n")
            print("Press the 'ENTER' key when ready...")
            os.system("pause")
            self.var()
        elif user_decision == "2":
            print("\nYou yelled out into the void...")
            print("Good choice, it seems the void is reacting.\n")

            return
        else:
            print("Invalid selection! Please make a valid selection.")
            user_input = input()
            return self.decision_handler(user_input)
            # The return statement will allow a function to return a value.


# Create a Class named Void:

class Void:
    # Class Definition:
    def __init__(self, name, age):
        # Properties:

        self.name = name
        self.age = age
        # self parameter is a reference to the current instance of the class, used to access class variables.
        # self can be renamed, but must be the first parameter of any class function, see above link.

    # Object Methods:

    def the_Void(self):
        print("I am " + self.name)
        print("I am " + self.age + " Well...maybe.\n")
        print("Press the 'ENTER' key when ready...")
        os.system("pause")
        print("\nListen to this programming joke:\n")
        # Function to call third-party package:
        # pyjokes.get_joke() passed as a parameter into the built-in print() function.
        print(pyjokes.get_joke())
        print("\nWhat did you think?")
        print("Press the 'ENTER' key when ready...")
        os.system("pause")
        print("Did you think you would discover absolute truth or the secrets of the universe here?!\n")
        print("Press the 'ENTER' key when ready...")
        os.system("pause")
        print("How about this, I'll tell you what you need to make a banana split...")
        # Python List Data Structure:
        mylist = ["banana", "ice cream", "strawberries", "strawberry syrup", "whip cream", "peanuts", "cherries"]
        # Calling the List to be printed to the console:
        print(mylist)
        print("Now, use your imagination and slap them together in a bowl...\n")
        print("Press the 'ENTER' key when ready...")
        os.system("pause")
        print("How's that for some truth! Not much of a secret though.\n")
        print("Press the 'ENTER' key when ready...")
        os.system("pause")
        # To call a function, use the function name followed by parenthesis.
        end()


# Create a Class named End_Credits:

class End_Credits:
    def __init__(self):
        pass

    # Object Methods:

    # To make this method a static method:
    @staticmethod
    def ending_credits():
        print(os.getcwd())
        cw = os.getcwd()
        filename = "credits.txt"
        abspath = os.path.join(cw, filename)
        print(abspath)

        # Python uses a built-in function (open()) to work with files.
        # It takes 2 parameters - filename and mode.
        # It has 4 different methods/modes for opening a file - read(r), append(a), write(w), create(x).
        # To write to a file, add a "w" or "a" parameter to the open() functions 2nd parameter.
        # To create a new file, use the open() method with the following parameters - "x", "a", "w".
        # This is what we do here, using the "w" parameter.
        with open(abspath, "w+") as keyfile:
            keyfile.writelines("\nNaN The Programmer is created by none other than that programmer named NaN.\n")
            keyfile.writelines("Catch the sequel(s) - NaN's never ending story in The Var.")

        # To open a file for reading, it is enough to specify the name of the file.
        # i.e.,
        # the 2nd parameter is not needed because "r" and "t" are default values that are not needed to be specified,
        # but here, it is specified.
        # The open function returns a file object, which has a read method for reading the content of the file.
        # Here, we are looping through the lines of the file to read the whole file line by line.
        with open("credits.txt", "r+") as keyfile:
            for lines in keyfile:
                print(lines)
        # Files must always be closed, but with the open method being utilized above,
        # the interpreter will close the file.

        return


# main() function:

def main():
    # Create an Object:

    C_Start = Start()

    The_Void = Void("The Void", "Eternal")

    End = End_Credits()

    # Call Object Methods:

    C_Start.start()

    print("\n")

    print("Press the 'ENTER' key when ready...")
    os.system("pause")

    The_Void.the_Void()

    print("\n")

    print("Press the 'ENTER' key when ready...")
    os.system("pause")

    End.ending_credits()

    # Object properties can be modified or deleted,
    # objects are deleted by using the del keyword.


if __name__ == "__main__":
    main()
