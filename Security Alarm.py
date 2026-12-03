### Lines 32, 33 and 34 would be replaced with differnt code and would not be in the final final version. 
### You would instead change the variables in the door and window functions on line 16 and 22 to
### the pyshical sensors on said doors and windows. You would also change lines 17 and 23s "yes" to
### the output from the physical sensors being activated.

def soundalarm():
    print("ALARM!!!!!!!!")
alarm = 0
activatealarm = str(input("Would you like to activate the alarm?"))
if activatealarm == "yes":
    alarm = alarm + 1
if activatealarm == "no":
    quit()

def doorsensor():
    doorsens = 0
    activatedoor = str(input("Would you like to activate the door sensor?")) 
    if activatedoor == "yes":
        doorsens = doorsens + 1

def windowsensor():
    windowsens = 0 
    activatewindsens = str(input("Would you like to activate window sensor?"))
    if activatewindsens == "yes":
        windsens = windowsens + 1


doorsensor()

windowsensor()

alarmtest= str(input("Would you like to do a alarm test?"))
if alarmtest == "yes":
    soundalarm()

if alarm == 2:
    soundalarm()