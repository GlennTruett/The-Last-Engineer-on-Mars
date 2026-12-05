# This is the beginning of OOP project.
# I am remaking the project last engineer on mars for OOP.
####################This is my import section##################################################
#This imports tkinter which is a GUI Library for python.  
import tkinter as tk
#Importing the random library will allow me to do random things in my code.
import random 
####################This is the end of my import section####################################################

####################This is the start of my class section######################################################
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


