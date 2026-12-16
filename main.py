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

import webbrowser                   #- for opening the browser to the game URL
from PIL import ImageGrab           #- for GUI automation, including screen detection and simulating key presses
import pyautogui                    #- for GUI automation, including screen detection and simulating key presses
import os                           #- for OS commands to clear the screen
from PIL import ImageGrab, Image    #- for capturing screenshots of the screen
import numpy as np                  #- for numerical operations, including pixel analysis of images
import time                         #-  for adding delays in the script
import cv2                          #- for image processing, including template matching to locate the dinosaur on the screen



# - Define "global" variables and functions

def clear_screen():
    if os.name == 'nt':  # 'nt' stands for Windows
        os.system('cls')
    else:  # For macOS and Linux (posix-based systems)
        os.system('clear')


filename = "images/dinosaur.png"

location = None

base_obstacle_threshold = 3000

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

""" print("Opening browser 🐥")

webbrowser.open(
    "https://elgoog.im/t-rex/"
)

time.sleep(5)                                                   #- wait for the browser to open and the game to load


pyautogui.click()                                               #- click on the browser window to make sure it's active
pyautogui.press("space")                                        #- press space to start the game

time.sleep(1)                                                   #- wait for the game to start

print("Game started 🎮")                                          #- just a confirmation message
 """

#! Trying to locate the resized image on the screen using pyautogui's locateOnScreen function

# ! Locate dinosaur using multi-scale image matching



base = Image.open(filename).convert("RGB")

print(f"Base image size: {base.size}")

# Capture the screen once for consistent comparisons
screen = ImageGrab.grab()

screen_array = np.array(screen.convert("RGB"))
screen_gray = cv2.cvtColor(
    screen_array,
    cv2.COLOR_RGB2GRAY
)

# Scales to experiment with
scales = [0.5, 0.75, 1.0, 1.25, 1.5]

best_confidence = -1.0
best_scale = None
best_location = None

for scale in scales:

    # Resize the reference image
    resized = base.resize(
        (
            max(1, int(base.width * scale)),
            max(1, int(base.height * scale))
        ),
        Image.Resampling.LANCZOS
        )

    template_array = np.array(resized)
    template_gray = cv2.cvtColor(template_array,cv2.COLOR_RGB2GRAY)
    height, width = template_gray.shape

    # Skip templates larger than the screenshot
    if (height > screen_gray.shape[0] or width > screen_gray.shape[1]):
        continue

    # Search for the template
    results = cv2.matchTemplate(screen_gray,template_gray,cv2.TM_CCOEFF_NORMED)

    # Get the highest matching score and location
    _, max_confidence, _, max_location = cv2.minMaxLoc(results)

    print(
        f"Scale: {scale} | "
        f"Confidence: {max_confidence:.3f} | "
        f"Location: {max_location}"
    )

    # Remember the highest-confidence match
    if max_confidence > best_confidence:

        best_confidence = max_confidence
        best_scale = scale
        best_location = (
            max_location[0],
            max_location[1],
            width,
            height
        )

# ! Validate the best match

MIN_CONFIDENCE = 0.60

location = None

if (best_location is not None and best_confidence >= MIN_CONFIDENCE):

    from collections import namedtuple

    Box = namedtuple(
        "Box",
        ["left", "top", "width", "height"]
    )

    location = Box(*best_location)

    print("\nBEST MATCH FOUND 🦖")
    print(f"Scale: {best_scale}")
    print(f"Confidence: {best_confidence:.3f}")
    print(f"Location: {location}")


    obstacle_threshold = int(base_obstacle_threshold * (best_scale ** 2))

    print(f"Best Scale: {best_scale}")
    print(f"Adjusted Obstacle Threshold: {obstacle_threshold}")

    # Save the matched screen area for verification
    matched_area = screen.crop(
        (
            location.left,
            location.top,
            location.left + location.width,
            location.top + location.height
        )
    )

    matched_area.save("images/match.png")

    # ! Define the scaled crash zone

    crash_left = location.left + location.width - int(20 * best_scale)
    crash_top = location.top
    crash_width = int(110 * best_scale)
    crash_height = location.height + int(10 * best_scale)

    crash_right = crash_left + crash_width
    crash_bottom = crash_top + crash_height

    # ! Capture and save the scaled crash zone

    crash_zone = screen.crop(
        (
            crash_left,
            crash_top,
            crash_right,
            crash_bottom
        )
    )

    crash_zone.save("images/crash_zone.png")

    print("Scaled crash zone saved! 💥")

    crash_zone.show()  # Display the crash zone for reference

    # ! Analyze crash zone

    crash_zone_array = np.array(crash_zone)

    dark_pixels = np.sum(
        crash_zone_array[:, :, :3] < pixel_threshold
    )

    obstacle_detected = (
        dark_pixels > obstacle_threshold
    )

    print(f"Dark Pixels: {dark_pixels}")
    print(f"Adjusted Threshold: {obstacle_threshold}")
    print(f"Obstacle Detected: {obstacle_detected}")

    print(f"Best Scale: {best_scale}")
    print(f"Crash Zone Position: ({crash_left}, {crash_top})")
    print(f"Crash Zone Dimensions: {crash_width} x {crash_height}")

    matched_area.show()  # Display the matched area for verification




else:
    print("\nNO RELIABLE DINOSAUR MATCH FOUND 😢")
    print(f"Highest confidence: {best_confidence:.3f}")

#! Now, empirically determined the crash zone

"""     crash_left = location.left + location.width - 20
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

    # //crash_zone.show()  # Display the crash zone for reference """

#! bring crash zone into Numpy array for pixel analysis

"""     # ? converted crash zone image into an array
    crash_zone_array = np.array(crash_zone)

    # ? counted the number of dark pixels in the crash zone array
    dark_pixels = np.sum(crash_zone_array < pixel_threshold)

    # ? if more than threshold, then we caught something
    obstacle_detected = dark_pixels > obstacle_threshold

    # ? some troubleshooting information
    print("Crash zone array shape: ", crash_zone_array.shape, "📦")
    # ? some troubleshooting information
    print("Number of dark pixels in crash zone: ", dark_pixels, "👾")
    # ? some troubleshooting information
    print("Obstacle Detected: ", obstacle_detected, "🦖") """
