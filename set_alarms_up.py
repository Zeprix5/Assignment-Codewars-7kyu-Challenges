"""Set the Alarms Up
https://www.codewars.com/kata/68c31c23f0aee823d84cdd42
In my solution to this kata I defined a function set_the_alarms_up this function starts with a string time in the format "HH:MM" and an integer n. 
The function returns a list of strings representing the next n alarm times, each 5 minutes apart. 
I used a for loop to generate the alarm times by incrementing the time by 5 minutes in each alarm.
"""
from datetime import datetime, timedelta

def set_the_alarms_up(time: str, n: int):
    alarms = []
    # parse given time
    t = datetime.strptime(time, "%H:%M")
    for i in range(n):
        alarms.append(t.strftime("%H:%M"))
        t += timedelta(minutes=5)
    return alarms