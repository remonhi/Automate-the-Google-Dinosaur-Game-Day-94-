# - Yellow -  Information with a general, but relative importance
# ? Orange -  Examples, abbreviations, acronyms, or explanations
# + Green -  Key words, proper nouns, dates, symbols or mathematical formulas
# ~ Blue -  Definitions of key words, or tabular data
# ! Pink - Important, relative to a test or my career
# * Purple -  Personal interest
# // Gray - Done

"""
    
Goal was to write a Python script to automate the playing of the Google Dinosaur Game, https://elgoog.im/t-rex/.
The script will use the pyautogui library to detect the dinosaur on the screen and simulate key presses to make it jump over obstacles.

"""

# - Import modules to follow my CONVENTIONS

import webbrowser

from PIL import ImageGrab           # - for GUI automation, including screen detection and simulating key presses
import pyautogui                    # - for GUI automation, including screen detection and simulating key presses
import os                           # - for OS commands to clear the screen
from PIL import ImageGrab, Image    # - for capturing screenshots of the screen
import numpy as np                  # - for numerical operations, including pixel analysis of images
import time                         # - for adding delays in the script




# - Define "global" variables and functions

def clear_screen():
    if os.name == 'nt':  # 'nt' stands for Windows
        os.system('cls')
    else:  # For macOS and Linux (posix-based systems)
        os.system('clear')

filename = "images/dinosaur.png"

location = None

obstacle_threshold = 5000

pixel_threshold = 100


# - Set up APIs - N/A

# - Start with my CONVENTION of introductory information

# - Setup APPLICATION LOGIC "layer" for business logic, routing, templates, etc.

# - Configure Flask-Login Login Manager - N/A

# - Setup APPLICATION LOGIC "layer" for business logic, routing, templates, etc.

# - Create a Database Layer - N/A

# - Return to APPLICATION LOGIC for the functions that execute the business logic.

print("+------- ------- ------- ------- ------- ------- -------+")
print("| Day 94 - Automate the Google Dinosaur Game            |")
print("+------- ------- ------- ------- ------- ------- -------+")

clear_screen()


#! start browwer to start the T-Rex game

print("Opening browser 🐥")

webbrowser.open(
    "https://elgoog.im/t-rex/"
)

time.sleep(5)                                                   #- wait for the browser to open and the game to load


pyautogui.click()                                               #- click on the browser window to make sure it's active
pyautogui.press("space")                                        #- press space to start the game

time.sleep(1)                                                   #- wait for the game to start

print("Game started 🎮")                                          #- just a confirmation message


#! Trying to locate the resized image on the screen using pyautogui's locateOnScreen function

base = Image.open(filename)

print(f"Base image size: {base.size}")

#//base.show()  # Display the base image for reference

try:
    location = pyautogui.locateOnScreen(    
        filename,
        confidence=0.5,
        grayscale=True
        )

    print(                                  # Printing the location of the detected image
        f"Found Location: {location} 🧭"
    )

except pyautogui.ImageNotFoundException:

    print(                                  # Well, did not find the image on the screen at this scale, so moving on to the next scale.
        
        f"NOT FOUND 😢"
    )

#! If the image was found on the screen, capture the matched area and save it as a new image file.

if location:                                

    matched_area = ImageGrab.grab(
        bbox=(
            location.left,
            location.top,
            location.left + location.width,
            location.top + location.height
        )
    )

    print("Captured dimensions of matched area: ", matched_area.size, "🏝️")

    matched_area.save(
        f"images/match.png"
    )

#//    matched_area.show()  # Display the matched area for reference

#! Now, empirically determined the crash zone

    crash_left = location.left + location.width - 20 
    crash_top = location.top
    crash_width = 110 
    crash_height = location.height + 10

    crash_zone = ImageGrab.grab(
        bbox=(
            crash_left,
            crash_top,
            crash_left + crash_width,
            crash_top + crash_height
        )
    )

    crash_zone.save(
        "images/crash_zone.png"
    )


    print("Crash zone saved 💥")

#//    crash_zone.show()  # Display the crash zone for reference

#! bring crash zone into Numpy array for pixel analysis

    crash_zone_array = np.array(crash_zone)                     #? converted crash zone image into an array 

    dark_pixels = np.sum(crash_zone_array < pixel_threshold)    #? counted the number of dark pixels in the crash zone array

    obstacle_detected = dark_pixels > obstacle_threshold        #? if more than threshold, then we caught something 

    print("Crash zone array shape: ", crash_zone_array.shape, "📦")   #? some troubleshooting information
    print("Number of dark pixels in crash zone: ", dark_pixels, "👾") #? some troubleshooting information
    print("Obstacle Detected: ", obstacle_detected, "🦖")             #? some troubleshooting information

 




