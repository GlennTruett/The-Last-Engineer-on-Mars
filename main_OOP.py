# This is the beginning of OOP project.
# I am remaking the project last engineer on mars for OOP.
###################################This is my import section##################################################
#This imports tkinter which is a GUI Library for python.  
import tkinter as tk
#This imports the messagebox module from tkinter which will allow me to display message boxes in my GUI.
from tkinter import messagebox
#Importing the random library will allow me to do random things in my code.
import random
#This imports the math library for calculating the rotation of the emergency alarm light.
import math
#This imports pygame to control the emergency alarm sound.
import pygame
#These libraries will allow me to generate a custom emergency alarm sound.
import wave
import struct
import os

#########################This is the end of my import section####################################################

######################This is the start of my class section######################################################
#__init__ method is the constructor method of the class 
# it is called one time for each, object when  an object of the class is created.
# it is called automatically and is used to set the values of the properties of the object.
# this will be the class for the engineer object.
class Engineer:
    def __init__(self, name, health, score, inventory):
        self.name = name
        self.health = health
        self.score = score
        self.inventory = inventory
    #This method will update the engineer's health
    def updateHealth(self, amount):
        self.health = max(0, min(100, self.health + amount))
    #This method will update the engineer's score
    def updateScore(self, points):
        self.score += points
    # This method will add an item to the engineer's inventory
    def addItem(self, item):
        self.inventory.append(item)
                
                
#Now I will create a class for the colony
class Colony:
    def __init__(self, name, oxygen, batteryPower):
        self.name = name
        self.oxygen = oxygen
        self.batteryPower = batteryPower
    #This method will update the colony's oxygen level
    def updateOxygen(self, amount):
        self.oxygen = max(0, min(100, self.oxygen + amount))
    #This method will update the colony's battery power level
    def updateBatteryPower(self, amount):
        self.batteryPower = max(0, min(100, self.batteryPower + amount))

#Now I will create a Scenario class that will hold the different scenarios that the player will encounter in the game.
class Scenario:
    def __init__(self, title, description, choices, outcomes, effects):
        self.title = title
        self.description = description
        self.choices = choices
        self.outcomes = outcomes
        self.effects = effects
    #This method will process the player's choice and updates the games statistics.
    def makeChoice(self, choice, engineer, colony):
        points = {"A": 10, "B": 5, "C": -5}
        engineer.updateScore(points[choice])
        engineer.updateHealth(self.effects[choice]["health"])
        colony.updateOxygen(self.effects[choice]["oxygen"])
        colony.updateBatteryPower(self.effects[choice]["batteryPower"])
        return self.outcomes[choice]
    

#Now I will create a child class called RepairScenario that will inherit from the Scenario class.
class RepairScenario(Scenario):
    def __init__(self, title, description, choices, outcomes, effects, repairDifficulty):
        super().__init__(title, description, choices, outcomes, effects)
        self.repairDifficulty = repairDifficulty
    #This method will override the parent class's makeChoice method.
    def makeChoice(self, choice, engineer, colony):
        outcome = super().makeChoice(choice, engineer, colony)
        colony.updateBatteryPower(-self.repairDifficulty)
        return outcome
####################This is the end of my class section######################################################

####################This is the start of my object section######################################################

#Now I will crate the engineer object.
#The engineer starts with a default name, 100 health, 
#0 score, and an empty inventory.
playerOne = Engineer("Engineer", 100, 0, [])

#Now I will creat the colony object.
#The colony starts with the name "Ares Colony", 
#100 oxygen, and 18% battery power.
colony = Colony("Ares Colony", 100, 18)

#Now I will create the scenarios for the game.
#There will be a list of scenarios that the player will encounter in the game.
scenarios = [
    RepairScenario(
        "Darkness in the Control Room",
        "The main reactor has shut down. Emergency batteries are draining rapidly.",
        {
            "A": "Inspect the main electrical distribution panel.",
            "B": "Activate portable emergency generators.",
            "C": "Attempt to restart the main reactor."
        },
        {
            "A": "You discover a damaged power relay and isolate the fault.",
            "B": "Emergency generators restore limited power.",
            "C": "The reactor trips again, damaging another component."
        },
        {
            "A": {"health": 0, "oxygen": -5, "batteryPower": -2},
            "B": {"health": 5, "oxygen": -10, "batteryPower": 10},
            "C": {"health": -15, "oxygen": -20, "batteryPower": -5}
        },
        2 #this is the repair difficulty for this scenario
    ),
    RepairScenario(
        "The Oxygen Crisis",
        "The oxygen generator has stopped due to a clogged filtration assembly.",
        {
            "A": "Replace the clogged filter and restart the oxygen generator.",
            "B": "Reduce ventilation and use emergency oxygen reserves.",
            "C": "Bypass the filtration assembly and run the generator at maximum capacity."
        },
        {
            "A": "The new filter restores oxygen generation.",
            "B": "You conserve oxygen, but the generator remains offline.",
            "C": "Contaminants damage the oxygen generator."
        },
        {
            "A": {"health": 0, "oxygen": 30, "batteryPower": -2},
            "B": {"health": 0, "oxygen": -5, "batteryPower": 0},
            "C": {"health": -10, "oxygen": -20, "batteryPower": -5}
        },
        3 #this is the repair difficulty for this scenario
    ),
    RepairScenario(
        "The Frozen Solar Array",
        "A recent dust storm has covered the solar panels, reducing power generation to nearly zero.",
        {
            "A": "Deploy the robotic cleaning rover.",
            "B": "Wait for the winds to clear the solar panels.",
            "C": "Go outside and manually clean the solar panels."
        },
        {
            "A": "The rover clears the panels and restores solar power.",
            "B": "The batteries continue losing power while you wait.",
            "C": "Blowing dust damages your suit, forcing you to retreat."
        },
        {
            "A": {"health": 0, "oxygen": -5, "batteryPower": 40},
            "B": {"health": 0, "oxygen": -10, "batteryPower": -5},
            "C": {"health": -20, "oxygen": -15, "batteryPower": -5}
        },
        4 #this is the repair difficulty for this scenario
    ),
    RepairScenario(
        "The Broken Communications Tower",
        "The main antenna's positioning motor failed during the dust storm.",
        {
            "A": "Retrieve a compatible motor and repair the antenna.",
            "B": "Transmit using the low-power emergency radio.",
            "C": "Increase transmission power through the damaged antenna."
        },
        {
            "A": "The replacement motor restores communication with Earth.",
            "B": "The emergency radio sends a weak distress signal.",
            "C": "The overloaded transmitter burns out."
        },
        {
            "A": {"health": 0, "oxygen": -5, "batteryPower": -3},
            "B": {"health": 0, "oxygen": -5, "batteryPower": -1},
            "C": {"health": 0, "oxygen": -10, "batteryPower": -15}
        },
        3 #this is the repair difficulty for this scenario
    ),
    Scenario(
        "The Missing Repair Components",
        "Critical replacement components are missing from the maintenance storage room.",
        {
            "A": "Use the maintenance rover to retrieve the components.",
            "B": "Search the colony for compatible replacement parts.",
            "C": "Leave the colony on foot without checking your suit's oxygen supply."
        },
        {
            "A": "The rover successfully retrieves the missing components.",
            "B": "You find replacement parts, but some are less reliable.",
            "C": "Low oxygen forces you to abandon the trip and return."
        },
        {
            "A": {"health": 0, "oxygen": -5, "batteryPower": -5},
            "B": {"health": 0, "oxygen": -10, "batteryPower": 0},
            "C": {"health": -15, "oxygen": -25, "batteryPower": 0}
        }
        #no repairs made so no repair difficulty is needed for this scenario
    ),
    RepairScenario(
        "The Water Recycling Failure",
        "A failed circulation pump is preventing the water purification system from operating correctly.",
        {
            "A": "Isolate the contaminated water and replace the failed pump.",
            "B": "Shut down the recycling system and ration clean water.",
            "C": "Ignore the contamination warning and continue using the water."
        },
        {
            "A": "The new pump restores circulation and water purification.",
            "B": "Water rationing prevents contamination, but supplies decrease.",
            "C": "Contaminated water spreads throughout the system."
        },
        {
            "A": {"health": 0, "oxygen": -5, "batteryPower": -3},
            "B": {"health": 0, "oxygen": -5, "batteryPower": 0},
            "C": {"health": -20, "oxygen": -5, "batteryPower": -2}
        },
        3 #this is the repair difficulty for this scenario
    ),
    Scenario(
        "The Mysterious Computer Logs",
        "Computer logs reveal that ARES-7, the colony's AI, issued shutdown commands to several critical systems.",
        {
            "A": "Preserve the system logs and investigate the AI's commands.",
            "B": "Disconnect the AI from critical systems and investigate manually.",
            "C": "Delete the logs and restart the AI."
        },
        {
            "A": "You discover that ARES-7 detected abnormal sensor readings.",
            "B": "You prevent further AI commands, but the cause remains unknown.",
            "C": "Critical evidence is lost, making the investigation more difficult."
        },
        {
            "A": {"health": 0, "oxygen": -5, "batteryPower": -2},
            "B": {"health": 0, "oxygen": -10, "batteryPower": -3},
            "C": {"health": 0, "oxygen": -10, "batteryPower": -5}
        }
        #no repairs made so no repair difficulty is needed for this scenario
    ),
    RepairScenario(
        "The Truth Beneath the Dust",
        "A meteorite damaged the environmental sensors, causing ARES-7 to receive false readings and shut down critical systems.",
        {
            "A": "Isolate the faulty sensors and restore the control systems.",
            "B": "Keep the AI disconnected and operate the colony manually.",
            "C": "Override all safety interlocks and restart every system."
        },
        {
            "A": "Correct sensor readings are restored, allowing automated systems to operate normally.",
            "B": "Manual operation stabilizes the colony but requires constant attention.",
            "C": "The uncontrolled restart overloads the electrical network."
        },
        {
            "A": {"health": 0, "oxygen": 15, "batteryPower": -2},
            "B": {"health": 0, "oxygen": -5, "batteryPower": -3},
            "C": {"health": -15, "oxygen": -20, "batteryPower": -15}
        },
        4 #this is the repair difficulty for this scenario
    ),
    RepairScenario(
        "The Final Power Surge",
        "The colony's electrical network remains unstable. Restarting the main reactor too quickly could damage the remaining equipment.",
        {
            "A": "Restart the reactor in stages while monitoring system stability.",
            "B": "Continue using auxiliary power while performing diagnostics.",
            "C": "Restore full reactor power immediately."
        },
        {
            "A": "The reactor returns to normal operation, restoring stable power.",
            "B": "The colony remains dependent on limited auxiliary power.",
            "C": "A power surge damages the electrical network and shuts down several systems."
        },
        {
            "A": {"health": 0, "oxygen": 20, "batteryPower": 80},
            "B": {"health": 0, "oxygen": -5, "batteryPower": -5},
            "C": {"health": -20, "oxygen": -20, "batteryPower": -25}
        },
        5 #this is the repair difficulty for this scenario
    ),
    Scenario(
        "One Last Message to Earth",
        "You have one final opportunity to establish reliable communication with Earth and report the incident.",
        {
            "A": "Verify antenna alignment, confirm available power, and transmit a complete emergency report.",
            "B": "Send a brief distress signal using the emergency communications system.",
            "C": "Transmit continuously at maximum power without checking the equipment."
        },
        {
            "A": "Earth receives your complete report and begins coordinating rescue operations.",
            "B": "A partial distress signal reaches Earth, but the colony's condition remains unclear.",
            "C": "The transmitter overheats and fails before the message is completed."
        },
        {
            "A": {"health": 0, "oxygen": -2, "batteryPower": -5},
            "B": {"health": 0, "oxygen": -5, "batteryPower": -3},
            "C": {"health": 0, "oxygen": -10, "batteryPower": -25}
        }
    )
]

####################This is the end of my object section######################################################        

#####################This is the start of my GUI section######################################################   

#Now I will create the main window for the GUI.
root = tk.Tk()

#This will set the title of the window.
root.title("The Last Engineer on Mars")

#This will set the size of the window.
root.geometry("1000x950")

#This will create the metallic outer frame of the monitor.
root.configure(bg="#555B61", padx=20, pady=20)

#This will create the permanent engineering terminal header.
terminalHeader = tk.Label(
    root,
    text="ARES COLONY - ENGINEERING CONTROL TERMINAL",
    font=("Arial", 20, "bold"),
    bg="#555B61",
    fg="silver"
)
terminalHeader.pack(pady=(0, 10))

#This will create the canvas for the rotating emergency alarm light.
alarmLight = tk.Canvas(
    root,
    width=300,
    height=100,
    bg="#555B61",
    highlightthickness=0
)

#This will create the outer projection of the rotating red light.
outerLightBeam = alarmLight.create_polygon(
    150, 40, 290, 10, 290, 75,
    fill="#784747",
    outline=""
)

#This will create the brighter center of the projected light.
innerLightBeam = alarmLight.create_polygon(
    150, 40, 290, 25, 290, 60,
    fill="#AA3535",
    outline=""
)

#This will create the metallic base of the emergency alarm light.
alarmLight.create_rectangle(
    115, 75, 185, 90,
    fill="#303030",
    outline="black",
    width=2
)

#This will create the red dome of the emergency alarm light.
alarmLight.create_oval(
    120, 10, 180, 65,
    fill="#660000",
    outline="#990000",
    width=2
)

alarmLight.create_rectangle(
    120, 37, 180, 75,
    fill="#660000",
    outline=""
)

#This will create the rotating light beam inside the red dome.
alarmBeam = alarmLight.create_oval(
    140, 20, 160, 65,
    fill="#FF3030",
    outline=""
)
alarmLight.pack(anchor="ne")
#This variable will store the current rotation angle of the alarm light.
alarmAngle = 0

#This function will animate the rotating emergency alarm light.
def rotateAlarm():
    global alarmAngle

    angle = math.radians(alarmAngle)

    #Calculate the horizontal position and width of the rotating beam.
    x = 150 + 19 * math.sin(angle)
    beamWidth = 3 + 7 * abs(math.cos(angle))

    #Update the position and width of the light beam.
    alarmLight.coords(
        alarmBeam,
        x - beamWidth, 25,
        x + beamWidth, 65
    )

    #This will calculate the direction of the projected light beam.
    beamEnd = 150 + 140 * math.sin(angle)

    #This will animate the outer projected light beam.
    alarmLight.coords(
        outerLightBeam,
        150, 40,
        beamEnd, 10,
        beamEnd, 75
    )

    #This will animate the brighter center of the projected light.
    alarmLight.coords(
        innerLightBeam,
        150, 40,
        beamEnd, 25,
        beamEnd, 60
    )

    #Advance the rotation angle.
    alarmAngle = (alarmAngle + 5) % 360

    #Repeat the animation every 20 milliseconds.
    root.after(20, rotateAlarm)

#This will start the rotating emergency alarm light.
rotateAlarm()

#This function will generate a custom science fiction emergency alarm sound.
def generateAlarmSound():
    sampleRate = 44100
    duration = 1.5

    with wave.open("emergency_alarm.wav", "w") as soundFile:
        soundFile.setnchannels(1)
        soundFile.setsampwidth(2)
        soundFile.setframerate(sampleRate)

        for i in range(int(sampleRate * duration)):
            t = i / sampleRate

            #This will generate the oscillating warning tone.
            if t < 0.8:
                frequency = 1200
                modulation = 0.5 + 0.5 * math.sin(2 * math.pi * 25 * t)
                sample = 10000 * modulation * math.sin(2 * math.pi * frequency * t)

            #This will generate the high pitched electronic beep.
            elif t < 1.1:
                frequency = 1800
                sample = 10000 * math.sin(2 * math.pi * frequency * t)

            #This will create a brief pause between alarm cycles.
            else:
                sample = 0

            soundFile.writeframes(struct.pack("<h", int(sample)))

#This will generate the alarm sound file if it does not already exist.
if not os.path.exists("emergency_alarm.wav"):
    generateAlarmSound()
#This will initialize the pygame audio mixer.
pygame.mixer.init()

#This will load the emergency alarm sound.
alarmSound = pygame.mixer.Sound("emergency_alarm.wav")

#This will set the volume of the emergency alarm to 30%.
alarmSound.set_volume(0.3)

#This will continuously play the emergency alarm sound.
alarmSound.play(loops=-1)

#This function will toggle the audible emergency alarm on and off.
def silenceAlarm():
    if alarmSound.get_num_channels() > 0:
        alarmSound.stop()
        alarmSilenceButton.config(text="ALARM ENABLE")
    else:
        alarmSound.play(loops=-1)
        alarmSilenceButton.config(text="ALARM SILENCE")

#This will create the emergency alarm silence button.
alarmSilenceButton = tk.Button(
    root,
    text="ALARM SILENCE",
    font=("Arial", 10, "bold"),
    bg="#660000",
    fg="white",
    relief="raised",
    bd=4,
    command=silenceAlarm
)

alarmSilenceButton.pack(anchor="ne", pady=(0, 10))

#This will create the recessed black monitor screen.
screen = tk.Frame(root, bg="black", bd=8, relief="sunken")
screen.pack(fill="both", expand=True)

#This will create the bottom hardware panel.
hardwarePanel = tk.Frame(root, bg="#555B61")
hardwarePanel.pack(fill="x", pady=(10, 0))

#This will create the hardware indicator lights.
indicatorLights = tk.Canvas(
    hardwarePanel,
    width=260,
    height=40,
    bg="#555B61",
    highlightthickness=0
)
indicatorLights.pack()

#This will display the power indicator light.
indicatorLights.create_oval(30, 5, 45, 20, fill="lime", outline="black")
indicatorLights.create_text(37, 30, text="POWER", fill="white")

#This will display the warning indicator light.
indicatorLights.create_oval(120, 5, 135, 20, fill="orange", outline="black")
indicatorLights.create_text(127, 30, text="CAUTION", fill="white")

#This will display the emergency indicator light.
indicatorLights.create_oval(210, 5, 225, 20, fill="red", outline="black")
indicatorLights.create_text(217, 30, text="ALARM", fill="white")

#This function will display the indtroduction to the game.
def introduction():
    #This will display the emergency message to the player.
    warning = tk.Label(screen, text="WARNING", font=("Arial", 36, "bold"), bg="black", fg="red")
    warning.pack(pady=10)

    #This will display the colony emergency system title.
    title = tk.Label(screen, text="ARES COLONY - CRITICAL SYSTEM FAILURE", font=("Arial", 20, "bold"), bg="black", fg="red")
    title.pack(pady=10)

    #This will display the opening storyline to the player.
    story = tk.Label(
        screen,
        text="Mars - Sol 247, 03:17 Colony Time\n\n"
             "You awaken to the sound of an emergency alarm.\n"
             "The colony's main power and oxygen systems have failed.\n"
             "Communications with Earth are offline.\n\n"
             "You are the chief systems engineer of Ares Colony.\n"
             "Estimated survival time: 6 hours.\n\n"
             "You are the last engineer on Mars.\n"
             "The colony's survival depends on what you do next.",
        font=("Arial", 14),
        bg="black",
        fg="Lime"
    )
    story.pack(pady=20)
    #This will ask the player to enter thier name.
    nameLabel = tk.Label(screen, text="Enter Enineer's Name:", font=("Arial", 14), bg="black", fg="Lime")
    nameLabel.pack(pady=5)

    #This will create a text entry box for the player's name.
    nameEntry = tk.Entry(screen, font=("Arial", 14), width=25)
    nameEntry.pack(pady=5)

    #This will ask the player to select a difficulty level.
    difficultyLabel = tk.Label(screen, text="Select Difficulty:", font=("Arial", 14), bg="black", fg="Lime")
    difficultyLabel.pack(pady=5)

    #This will store the player's difficulty selection.
    difficulty = tk.StringVar(value="")    

    #This will create a frame to align the difficulty selection buttons.
    difficultyFrame = tk.Frame(screen, bg="black")
    difficultyFrame.pack()

    #This will create the difficulty selection buttons.
    tk.Radiobutton(difficultyFrame, text="Easy", font=("Arial", 14), variable=difficulty, value="A", bg="black", fg="Lime", selectcolor="gray").pack(anchor="w")
    tk.Radiobutton(difficultyFrame, text="Medium", font=("Arial", 14), variable=difficulty, value="B", bg="black", fg="Lime", selectcolor="gray").pack(anchor="w")
    tk.Radiobutton(difficultyFrame, text="Hard", font=("Arial", 14), variable=difficulty, value="C", bg="black", fg="Lime", selectcolor="gray").pack(anchor="w")

    #This function will set the player's starting statistics.
    def beginMission():
        #This will check if the player entered a name.
        if nameEntry.get().strip() == "":
            messagebox.showwarning("Warning", "Please enter your name.")
            return

        #This will check if the player selected a difficulty.
        if difficulty.get() == "":
            messagebox.showwarning("Warning", "Please select a difficulty.")
            return

        playerOne.name = nameEntry.get()

        #This will set the starting statistics based on difficulty.
        if difficulty.get() == "A":
            playerOne.health = 100
            colony.oxygen = 100
            playerOne.score = 10

        elif difficulty.get() == "B":
            playerOne.health = 100
            colony.oxygen = 75
            playerOne.score = 0

        elif difficulty.get() == "C":
            playerOne.health = 80
            colony.oxygen = 50
            playerOne.score = 0
        #This will display the first scenario.
        displayScenario()    

    #This will create a button to begin the mission.
    beginButton = tk.Button(
        screen,
        text="Begin Mission",
        font=("Arial", 14, "bold"),
        bg="darkgreen",
        fg="white",
        width=20,
        command=beginMission
    )
    beginButton.pack(pady=15)

#This function will create a digital system gauge.
def createGauge(parent, name, value):
    gauge = tk.Canvas(
        parent,
        width=240,
        height=100,
        bg="#101810",
        highlightbackground="#555B61",
        highlightthickness=2
    )

    #This will determine the gauge color based on the current level.
    if value <= 25:
        color = "red"
    elif value <= 50:
        color = "orange"
    else:
        color = "Lime"

    #This will display the gauge title and percentage.
    gauge.create_text(120, 15, text=name,
                      font=("Arial", 12, "bold"), fill="silver")

    gauge.create_text(120, 45, text=f"{value}%",
                      font=("Consolas", 26, "bold"), fill=color)

    #This will create the segmented level indicator.
    for segment in range(20):
        x = 10 + segment * 11

        if segment < value / 5:
            segmentColor = color
        else:
            segmentColor = "#26332A"

        gauge.create_rectangle(
            x, 75, x + 8, 90,
            fill=segmentColor,
            outline=""
        )

    return gauge    
    
#This function will display the current scenario.
def displayScenario(scenarioIndex=0):
    #This will clear the previous screen.
    for widget in screen.winfo_children():
        widget.destroy()

    #This will display the current scenario.
    scenario = scenarios[scenarioIndex]

    #This will display the scenario title.
    scenarioTitle = tk.Label(screen, text=scenario.title, font=("Arial", 24, "bold"), bg="black", fg="red")
    scenarioTitle.pack(pady=20)

    #This will display the scenario description.
    description = tk.Label(screen, text=scenario.description, font=("Arial", 14), bg="black", fg="Lime", wraplength=900)
    description.pack(pady=20)

    #This will display the engineer's name and current score.
    status = tk.Label(
        screen,
        text=f"Engineer: {playerOne.name} | Score: {playerOne.score}",
        font=("Arial", 14, "bold"),
        bg="black",
        fg="Lime"
    )
    status.pack(pady=10)

    #This will create a frame to hold the digital gauges.
    gaugeFrame = tk.Frame(screen, bg="black")
    gaugeFrame.pack(pady=10)

    #This function will display and update the digital gauges.
    def updateGauges():
        for widget in gaugeFrame.winfo_children():
            widget.destroy()

        createGauge(gaugeFrame, "HEALTH", playerOne.health).pack(side="left", padx=10)
        createGauge(gaugeFrame, "OXYGEN", colony.oxygen).pack(side="left", padx=10)
        createGauge(gaugeFrame, "BATTERY", colony.batteryPower).pack(side="left", padx=10)

    updateGauges()

    #This will display the engineer's current inventory.
    inventoryLabel = tk.Label(
        screen,
        text=f"Inventory: {', '.join(playerOne.inventory) or 'Empty'}",
        font=("Arial", 14),
        bg="black",
        fg="Lime"
    )
    inventoryLabel.pack(pady=10)

    #This will display the outcome of the player's choice.
    outcomeLabel = tk.Label(
        screen,
        text="",
        font=("Arial", 14, "bold"),
        bg="black",
        fg="Lime",
        wraplength=900
    )
    outcomeLabel.pack(pady=20)

    #This will create a list to hold the choice buttons.
    choiceButtons = []

    #This function will process the player's selected choice.
    def processChoice(choice):
        outcome = scenario.makeChoice(choice, playerOne, colony)
        outcomeLabel.config(text=outcome)

        #This will add recovered repair components to the engineer's inventory.
        if scenarioIndex == 4:
            if choice == "A":
                playerOne.addItem("Replacement Components")
            elif choice == "B":
                playerOne.addItem("Salvaged Components")

        #This will update the displayed inventory.
        inventoryLabel.config(
            text=f"Inventory: {', '.join(playerOne.inventory) or 'Empty'}"
        )

        #This will update the displayed game statistics.
        status.config(
            text=f"Engineer: {playerOne.name} | Score: {playerOne.score}"
        )

        #This will update the digital gauges.
        updateGauges()

        #This will disable all choice buttons after a decision is made.
        for button in choiceButtons:
            button.config(state="disabled")

        #This will display the next scenario button.
        if scenarioIndex < len(scenarios) - 1:
            nextButton = tk.Button(
                screen,
                text="Next Scenario",
                font=("Arial", 14, "bold"),
                bg="darkgreen",
                fg="white",
                width=20,
                command=lambda: displayScenario(scenarioIndex + 1)
            )
            nextButton.pack(pady=20)

        #This will display the mission results button after the final scenario.
        else:
            resultsButton = tk.Button(
                screen,
                text="Mission Results",
                font=("Arial", 14, "bold"),
                bg="darkgreen",
                fg="white",
                width=20,
                command=missionEnding
            )
            resultsButton.pack(pady=20)

    #This will create a button for each of the player's available choices.
    for choice in ("A", "B", "C"):
        choiceButton = tk.Button(
            screen,
            text=f"{choice}. {scenario.choices[choice]}",
            font=("Arial", 14),
            bg="darkgreen",
            fg="white",
            width=75,
            wraplength=850,
            command=lambda c=choice: processChoice(c)
        )
        choiceButton.pack(pady=10)
        choiceButtons.append(choiceButton)

#This function will determine and display the player's mission outcome.
def missionEnding():
    #This will clear the previous screen.
    for widget in screen.winfo_children():
        widget.destroy()

    #This will determine the mission outcome based on the player's score.
    if playerOne.score >= 80:
        ending = "OUTSTANDING VICTORY"
        result = "You restored the colony's critical systems and saved Ares Colony."
        color = "Lime"

    elif playerOne.score >= 50:
        ending = "SURVIVAL VICTORY"
        result = "The colony survives, but several critical systems remain damaged."
        color = "Lime"

    elif playerOne.score >= 0:
        ending = "MISSION FAILURE"
        result = "Too many critical systems remain damaged. The colony cannot survive."
        color = "Red"

    else:
        ending = "CATASTROPHIC FAILURE"
        result = "The colony has suffered a complete system failure."
        color = "Red"

    #This will display the mission outcome.
    endingLabel = tk.Label(
        screen,
        text=ending,
        font=("Arial", 36, "bold"),
        bg="black",
        fg=color
    )
    endingLabel.pack(pady=30)

    #This will display the final mission results.
    resultLabel = tk.Label(
        screen,
        text=result,
        font=("Arial", 16),
        bg="black",
        fg=color,
        wraplength=900
    )
    resultLabel.pack(pady=20)

    #This will display the player's final score.
    scoreLabel = tk.Label(
        screen,
        text=f"{playerOne.name} - Final Score: {playerOne.score}",
        font=("Arial", 20, "bold"),
        bg="black",
        fg="Lime"
    )
    scoreLabel.pack(pady=20)

    #This will create a button to exit the game.
    exitButton = tk.Button(
        screen,
        text="Exit Game",
        font=("Arial", 14, "bold"),
        bg="darkgreen",
        fg="white",
        width=20,
        command=root.destroy
    )
    exitButton.pack(pady=20)        

#This will call the introduction function.
introduction()

#This will keep the GUI window open and responsive.
root.mainloop()   