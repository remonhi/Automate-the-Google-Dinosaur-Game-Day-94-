# Day 94 - Automate the Google Dinosaur Game

## Course Requirements 🦖

    On Chrome, when you try to access a website and your internet is down, you see a little dinosaur. (Apparently because dinosaurs have short arms and they "can't reach" your website. On the page, there is a hidden game, if you hit space bar you can play the T-rex run game.

    Alternatively you can access the game directly here:
    https://elgoog.im/t-rex/

    You goal is to write a Python script to automate the playing of this game. Your program will look at the pixels on the screen to determine when it needs to hit the space bar and play the game automatically.

    You can see what it looks like when the game is automated with a bot:
    https://elgoog.im/t-rex/?bot

    You might want to look up these two packages:
    
    https://pypi.org/project/Pillow/
    https://pyautogui.readthedocs.io/en/latest/

## Development Notes 😄

### 12/5/267-, Getting Organized 📋

Okay, for my Professional Portfolio the status is...

Day 82 - Text to Morse Code Converter ✅
Day 83 - Portfolio Website (my pride and joy) ✅❤️
Day 84 - Tick Tac Toe ✅
Day 85 - Image Watermarking Desktop app ✅
Day 86 - Typing Speed Test (what a nightmare) ✅
Day 87 - Breakout Game (okay, a little fun) ✅
Day 88 - Cafe and Wifi Website (hmmm, feels like already done but need to check...regardless make this work for home)
Day 89 - Todo List
Day 90 - Disappearing Text Writing App (Write for Your Life) ✅👾👍🏾
Day 91 - Convert PDF to Audiobook (and then research opposite direction of MP3 to text transcriber)
Day 92 - Image Colour Palette Generator👾✅
Day 93 - Custom Web Scrapper
Day 94 - Automate the Google Dinosaur Game👾⬅️
Day 95 - Space Invaders 👾
Day 96 - Custom API Website
Day 97 - An Online Shop
Day 98 - Custom Automation
Day 99 - Analylze and Visualize the Space Race
Day 100 - Analyze Dealths involving Police in the United States

I got started with setting up my "starting code" using 'Day 94'...

    Moved to local directory on "development system" → cd /Users/remon/Documents/Python/100 Days of Code (Udemy)
    Copied the previous project → cp -R 'Day 92' 'Day 94'
    Deleted everything to leave... [career knowledge]

        .
        ├── .gitignore
        ├── lib.py
        ├── main.py
        └── README.md

    Created a new virtual environment → source venv/bin/activate
    Also trimmed main.py to a print() line → [Python knowledge]
    Installed packages → pip install pillow pyautogui
    Saved package configuration → pip freeze > requirements.txt
    Updated README.md → 🙂

From there, are my initial thoughts...

    1. This is not a web project
    2. First I need to do some research 
    3. Understand how to user this in "real world" 
    4. Hopefully this all make sense after research 


### 12/6/26, Research & Planning ✅

1. Check out and play the 'Chrome Dinosaur Game', https://elgoog.im/dinosaur-game/ ☑️
2. Review the exmaple,  https://elgoog.im/t-rex/?bot - Hmmm, even this one only jumps once. 😄
3. Study Pillow, https://pypi.org/project/Pillow/ - Did not figure out much here. ☑️
4. Study PyAutoGUI, https://pyautogui.readthedocs.io/en/latest/ (wonder if like Tcl/Tk) - Not sure how to identify objects. ☑️
5. Layout attack plan
    a. Open browser and link 
    b. Start game with hitting space bar
    c. Take screen shots
    d. Look for differences
    e. Then, jump

    ...okay, put my ideas in to LLM.  After some "back and forth" came up with a plan.


### 12/6/26-, Development Work

1. Setup repository for code ☑️

    a. Started with...

        .
        ├── .gitignore
        ├── images
        ├── lib.py
        ├── main.py
        ├── README.md
        └── requirements.txt

    b. At Git Hub, created https://github.com/remonhi/Automate-the-Google-Dinosaur-Game-Day-94-

    c. Synced everything up...

        git init
        git add .
        git commit -m "Day 94 - Project initialized"
        git branch -M main
        git remote add origin git@github.com:remonhi/Automate-the-Google-Dinosaur-Game-Day-94-.git
        git remote -v
        ssh -T git@github.com
        git push -u origin main

2. Locate the dinosaur on screen using image matching (prove the theory) ☑️
    - Did a screenshot of the dinosaur 
    - Updated "test" code 
    - Ran code but got error "could not create image from display" 
    - Yes, had to enable 'Screen & Audio Recording' for Terminal in system setting
    - Did some experiments, but not finding dinosauar
    - Then, went down 2nd rabbit hole... ⬅️
        - Ask Copilot if how to test if I have dual screens - Just becomes one screen. ✔
        - Then, run option to resize dynamicially

3. Capture screenshots relative to the dinosaur - see tag 'day94-prototype' ☑️

4. Define a crash zone relative to the dinosaur - see tag 'day94-crash-zone' ☑️

5. Convert screenshots to NumPy arrays and inspect pixel data - see tag 'day94-dark-zone' ☑️

    ...note that some empereical stuides of gray areas...

    Empty crash zone       =   696
    Small cactus           =  8238
    Large cactus cluster   = 15126

6. Detect when an obstacle enters the danger zone - see #5 ☑️

7. Launch Chrome and start the game automatically

8. Trigger jumps using PyAutoGUI

9. Tune timing and detection reliability

10. Clean up the code
 

### TBD, Wrapping Up 

1. Documentation (updating README.md) - 

2. Revision Control (updating Git Hub) - 

    Update requirements.txt →

        source venv/bin/activate
        pip freeze > requirements.txt

    Push to Git Hub (with naming convention) →

        git status
        git add .
        git commit -m "Day 92 - Image Color Palette Generator completed"
        git push origin main
        git tag -a day92 -m "Image Color Palette Generator completed"
        git push origin day92




5.  Lessons -

    Overview - I found this project interesting because the "baseline" Python development was actually the easy part. Most of the work came from refreshing skills that I had not used recently. I revisited Flask concepts, especially template inheritance, which I had become somewhat obsessed with while building my Portfolio Website project from Day 83. I also needed to refresh my NumPy knowledge from Day 77, but that came back surprisingly quickly. The real grind, or perhaps "rabbit hole," was everything surrounding the application: HTML, CSS, page layout, user experience, deployment, and server configuration. Even using an LLM for research and guidance did not eliminate the amount of effort required. In the end, the web development and infrastructure work took far more time than the core Python programming.  I also ran into several server configuration and deployment issues that drove me a little crazy but ultimately helped me learn more about hosting and troubleshooting production applications.

    Product - You can view the finished application at https://waterlemonadeandwhiskey.com/icpg/. I intentionally chose to keep the solution simple and focused on the project requirements. Along the way, I went down a few rabbit holes and had to stop myself from endlessly tweaking and expanding the application. I already have several ideas for future enhancements, but I decided it was important to finish and deploy a working product instead of continuously adding new features.

    Code - The source code is available at https://github.com/remonhi/Image-Color-Palette-Generator-Day-92

    Lesson Learned - The biggest lesson for me was the importance of keeping technical skills fresh. Over the last several months, I had other priorities and did not spend as much time coding as I would have liked. As a result, I spent additional time relearning concepts that had once been familiar.

    Going Forward - My goal is to spend at least 15 minutes every day working on a development project. This experience reminded me that consistency is more important than marathon coding sessions. I do not need to grind for hours every day. Small, steady progress keeps the skills fresh and makes future projects much easier to tackle.  

6.  Future -

    a. With next 'Portfolio Website' project...
        i. First come up with a 'short_footer.html' to import 
        ii. Copy the deployment steps from 'Day 92' (just start with entire pull from GitHub)

    b. Address how to make site require logins
    
    c. Evaluate how to decide what each users has access to from site.

    d. Perhaps even have a different number of menu items for each user (much much later)

