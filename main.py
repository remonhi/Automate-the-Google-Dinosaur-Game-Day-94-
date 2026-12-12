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

from PIL import ImageGrab
# - for GUI automation, including screen detection and simulating key presses
import pyautogui
import os                           # - for OS commands to clear the screen
from PIL import ImageGrab, Image    # - for capturing screenshots of the screen


# - Define "global" variables and functions

def clear_screen():
    if os.name == 'nt':  # 'nt' stands for Windows
        os.system('cls')
    else:  # For macOS and Linux (posix-based systems)
        os.system('clear')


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

base = Image.open("images/dinosaur.png")

# Getting the size of the base image to use for scaling
print(base.size)

# Trying different scales to see how well the image detection works at different sizes
for scale in [0.5, 0.75, 1.0, 1.25, 1.5]:

    location = None  # Resetting the location variable for each scale

    resized = base.resize(
        (
            int(base.width * scale),
            int(base.height * scale)
        )
    )

    # Yes, to see how well the image detection works at different sizes.
    filename = f"images/dinosaur_{scale}.png"
    # Hmmm, I wonder if the image detection will work better with a smaller or larger image.
    resized.save(filename)

    try:
        location = pyautogui.locateOnScreen(    # Trying to locate the resized image on the screen using pyautogui's locateOnScreen function
            filename,
            confidence=0.5,
            grayscale=True
        )

        print(                                  # Printing the location of the detected image
            f"FOUND | Scale: {scale} | "
            f"Location: {location}"
        )

    except pyautogui.ImageNotFoundException:

        print(
            # Well, did not find the image on the screen at this scale, so moving on to the next scale.
            f"NOT FOUND | Scale: {scale}"
        )


    if location:            # If the image was found on the screen, capture the matched area and save it as a new image file.

        matched_area = ImageGrab.grab(
            bbox=(
                location.left,
                location.top,
                location.left + location.width,
                location.top + location.height
            )
        )

        matched_area.save(
            f"images/match_{scale}.png"
        )
