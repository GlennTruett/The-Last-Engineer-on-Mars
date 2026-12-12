#import the libraries we need for this program
#we will need a test library to run our tests
import pytest

#now lets import the functions we want to test from our main.py file
from main import display_statistics, difficulty_stats, update_stats

#now we will write our test cases for the display_statistics function
#Test the starting statistics display

#Test #1 Testing the Health display.
def test_display_health(capsys):
    display_statistics(100, 100, 10, 18)

    output = capsys.readouterr().out
    assert "Health: 100%" in output
    
#Test #2 Testing the Oxygen display.
def test_display_oxygen(capsys):
    display_statistics(100, 100, 10, 18)

    output = capsys.readouterr().out
    assert "Oxygen: 100%" in output

#Test #3 Testing the Score display.
def test_display_score(capsys):
    display_statistics(100, 100, 10, 18)

    output = capsys.readouterr().out
    assert "Score 10" in output

#Test #4 Testing the Battery Power display.
def test_display_batteryPower(capsys):
    display_statistics(100, 100, 10, 18)

    output = capsys.readouterr().out
    assert "Battery Power: 18%" in output   

#Test the starting statistics for Easy difficulty
def test_difficulty_easy():
    result = difficulty_stats(0, 0, 0, "A", 18)

    assert result == (100, 100, 10, "A", 18)


#Test the starting statistics for Medium difficulty
def test_difficulty_medium():
    result = difficulty_stats(0, 0, 0, "B", 18)

    assert result == (100, 75, 0, "B", 18)


#Test the starting statistics for Hard difficulty
def test_difficulty_hard():
    result = difficulty_stats(0, 0, 0, "C", 18)

    assert result == (80, 50, 0, "C", 18)

   #Test the statistics update for choice A
def test_update_stats_A():
    result = update_stats(100, 100, 10, "A", 18)

    assert result == (100, 95, 20, "A", 18)


#Test the statistics update for choice B
def test_update_stats_B():
    result = update_stats(80, 75, 0, "B", 18)

    assert result == (85, 65, 5, "B", 18)


#Test the statistics update for choice C
def test_update_stats_C():
    result = update_stats(80, 50, 0, "C", 18)

    assert result == (65, 30, -5, "C", 18)
     