# Importing libraries

import math as m    # Importing mathematical functions for physics calculation
from tkinter import *   # Importing library to allow for a GUI
import tkinter.font as tkf      # Importing font library to better organise the GUI with different fonts
import matplotlib.pyplot as plt     # Importing library to present the results of physical calculations as a graphical output
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg     # Allow graphical outputs to be embedded into UI
import time as t    # Allow pausing of simulation for a given time increment
import datetime as dt   # Timestamp saved graph files

# Assigning constants

PI = m.pi
GRAVITATIONAL_CONSTANT = 6.6743 * 10 ** -11
MASS_EARTH = 5.972 * 10 ** 24
RADIUS_EARTH = 6378 * 10 ** 3
SURFACE_FIELD_STRENGTH = 9.80665
TEMP_AT_SEA_LEVEL = 288
PRESSURE_AT_SEA_LEVEL = 101325
MOLAR_MASS_DRY_AIR = 0.02896968
UNIVERSAL_GAS_CONSTANT = 8.31432
SPECIFIC_GAS_CONSTANT = 287.0500676
KARMAN_LINE_ALTITUDE = 100000


# Building the Rocket Designer Window

class RocketDesigner:
    def __init__(self):
        # Creates the window, gives it a title and sets dimensions
        self.root = Tk()
        self.root.title("Rocket Design")
        self.root.geometry("1440x840+200+50")
        self.createVariables()      # Initialises variables that will be assigned the input values
        self.createFonts()      # Creates fonts
        self.createSimulation()     # Simulation object created - composition relationship
        self.createWidgets()        # All buttons, frames, etc., created in the main window.
        self.root.protocol("WM_DELETE_WINDOW", self.closeApp)       # Ensures programme ends when Rocket Design window is closed

    def createVariables(self):
        # Creates variables for each possible input and sets a data type if required
        self.airResistanceVar = BooleanVar()
        self.launchAngleVar = DoubleVar()
        self.rocketMassVar = StringVar(value=0.0)       # Start value set to 0.0 so entry looks more natural
        self.rocketHeightVar = StringVar(value=0.0)
        self.rocketDiameterVar = StringVar(value=0.0)
        self.thrustSizeVar = StringVar(value=0.0)
        self.windSpeedVar = StringVar(value=0.0)
        self.windDirectionVar = BooleanVar()
        self.dragSizeVar = DoubleVar()
        self.fuelMassVar = StringVar(value=0.0)
        self.fuelBurnRateVar = StringVar(value=0.0)

    def createFonts(self):
        self.buttonFont = tkf.Font(size=20, weight=tkf.BOLD)
        self.labelFont = tkf.Font(size=12, weight=tkf.BOLD)
        self.smallerFont = tkf.Font(size=12, weight=tkf.NORMAL)

    def createSimulation(self):
        self.simulation = Simulation(self)

    def createWidgets(self):
        # Start Simulation Button
        startButton = Button(self.root, text="START SIMULATION", bg="green", activebackground="light green", font=self.buttonFont,
                             command=self.startSim)
        startButton.pack()

        # Creates canvas and a visual representation of a rocket within it
        rocketView = Canvas(self.root, width=720, height=360, bg="white")
        rocketView.create_rectangle(0, 330, 720, 360, fill="black")
        rocketView.create_rectangle(345, 330, 375, 230, fill="blue")
        rocketView.create_polygon(345, 230, 360, 190, 375, 230, fill="red")
        rocketView.pack()

        # Checkbutton for Air Resistance
        airResistanceCheck = Checkbutton(self.root, text="Air Resistance", font=self.smallerFont,
                                         variable=self.airResistanceVar)
        airResistanceCheck.place(x=1100, y=100)

        # Creates location for error label which will be given a new value for 'text' if there is an error in the inputs
        self.errorLabel = Label(self.root, text="", font=self.labelFont, fg="red")
        self.errorLabel.pack()

        # Frame for the first row of inputs
        firstRowFrame = Frame(self.root, width=1080, pady=50)
        firstRowFrame.pack()

        # Frame for the second row of inputs
        secondRowFrame = Frame(self.root)
        secondRowFrame.pack()

        # Launch Angle Input
        launchAngleFrame = Frame(firstRowFrame, padx=50)
        launchAngleFrame.pack(side=LEFT)
        launchAngleLabel = Label(launchAngleFrame, text="Launch Angle (°)", font=self.labelFont)
        launchAngleLabel.pack()
        launchAngleScale = Scale(launchAngleFrame, from_=5, to=90, orient=HORIZONTAL, troughcolor="grey",
                                 variable=self.launchAngleVar)
        launchAngleScale.pack()

        # Rocket Mass Input
        rocketMassFrame = Frame(firstRowFrame, padx=50)
        rocketMassFrame.pack(side=LEFT)
        rocketMassLabel = Label(rocketMassFrame, text="Rocket Mass (kg)", font=self.labelFont)
        rocketMassLabel.pack()
        rocketMassEntry = Entry(rocketMassFrame, bg="grey", textvariable=self.rocketMassVar, fg="#404040")
        rocketMassEntry.pack()

        # Rocket Height Input
        rocketHeightFrame = Frame(firstRowFrame, padx=50)
        rocketHeightFrame.pack(side=LEFT)
        rocketHeightLabel = Label(rocketHeightFrame, text="Rocket Height (m)", font=self.labelFont)
        rocketHeightLabel.pack()
        rocketHeightEntry = Entry(rocketHeightFrame, bg="grey", textvariable=self.rocketHeightVar, fg="#404040")
        rocketHeightEntry.pack()

        # Rocket Diameter Input
        rocketDiameterFrame = Frame(firstRowFrame, padx=50)
        rocketDiameterFrame.pack(side=LEFT)
        rocketDiameterLabel = Label(rocketDiameterFrame, text="Rocket Diameter (m)", font=self.labelFont)
        rocketDiameterLabel.pack()
        rocketDiameterEntry = Entry(rocketDiameterFrame, bg="grey", textvariable=self.rocketDiameterVar, fg="#404040")
        rocketDiameterEntry.pack()

        # Thrust Size Input
        thrustFrame = Frame(firstRowFrame, padx=50)
        thrustFrame.pack(side=LEFT)
        thrustLabel = Label(thrustFrame, text="Thrust (N)", font=self.labelFont)
        thrustLabel.pack()
        thrustEntry = Entry(thrustFrame, bg="grey", textvariable=self.thrustSizeVar, fg="#404040")
        thrustEntry.pack()

        # Wind Speed Input
        windSpeedFrame = Frame(secondRowFrame, padx=50)
        windSpeedFrame.pack(side=LEFT)
        windSpeedLabel = Label(windSpeedFrame, text="Wind Speed (m/s)", font=self.labelFont)
        windSpeedLabel.pack()
        windSpeedEntry = Entry(windSpeedFrame, bg="grey", textvariable=self.windSpeedVar, fg="#404040")
        windSpeedEntry.pack()

        # Wind Direction Input
        windDirectionFrame = Frame(secondRowFrame, padx=50)
        windDirectionFrame.pack(side=LEFT)
        windDirectionLabel = Label(windDirectionFrame, text="Wind Direction", font=self.labelFont)
        windDirectionLabel.pack()

        eastDirectionButton = Radiobutton(windDirectionFrame, text="East", value=True, font=self.smallerFont,
                                          variable=self.windDirectionVar)
        eastDirectionButton.pack(side=LEFT)

        westDirectionButton = Radiobutton(windDirectionFrame, text="West", value=False, font=self.smallerFont,
                                          variable=self.windDirectionVar)
        westDirectionButton.pack(side=LEFT)

        # Coefficient of Drag Input
        dragSizeFrame = Frame(secondRowFrame, padx=50)
        dragSizeFrame.pack(side=LEFT)
        dragSizeLabel = Label(dragSizeFrame, text="Drag Size (x0.1)", font=self.labelFont)
        dragSizeLabel.pack()
        dragSizeScale = Scale(dragSizeFrame, from_=1, to=10, orient=HORIZONTAL, troughcolor="grey",
                              variable=self.dragSizeVar)
        dragSizeScale.pack()

        # Starting Fuel Mass Input
        fuelMassFrame = Frame(secondRowFrame, padx=50)
        fuelMassFrame.pack(side=LEFT)
        fuelMassLabel = Label(fuelMassFrame, text="Fuel Mass (kg)", font=self.labelFont)
        fuelMassLabel.pack()
        fuelMassEntry = Entry(fuelMassFrame, bg="grey", textvariable=self.fuelMassVar, fg="#404040")
        fuelMassEntry.pack()

        # Fuel Burn Rate Input
        fuelBurnRateFrame = Frame(secondRowFrame, padx=50)
        fuelBurnRateFrame.pack(side=LEFT)
        fuelBurnRateLabel = Label(fuelBurnRateFrame, text="Fuel Burn Rate (kg/min)", font=self.labelFont)
        fuelBurnRateLabel.pack()
        fuelBurnRateEntry = Entry(fuelBurnRateFrame, bg="grey", textvariable=self.fuelBurnRateVar, fg="#404040")
        fuelBurnRateEntry.pack()

    def startSim(self):
        try:        # Attempts to get all required values for code to run from what user has input and convert to float
                    # If this works, they will be assigned to new variables
            rocketMass = float(self.rocketMassVar.get())
            rocketHeight = float(self.rocketHeightVar.get())
            rocketDiameter = float(self.rocketDiameterVar.get())
            thrustSize = float(self.thrustSizeVar.get())
            fuelMass = float(self.fuelMassVar.get())
            fuelBurnRate = float(self.fuelBurnRateVar.get())
            launchAngle = float(self.launchAngleVar.get())
            windSpeed = float(self.windSpeedVar.get())
            dragSize = float(self.dragSizeVar.get())
        except ValueError:
            self.errorLabel.config(text="All inputs must be numbers!")      # If they cannot be converted to floats, error message will appear
            return  # Prevents simulation from running when inputs are invalid
        reqAttributes = [rocketMass, rocketHeight, rocketDiameter, thrustSize, fuelMass, fuelBurnRate]
        reqParameters = ["Rocket Mass", "Rocket Height", "Rocket Diameter", "Thrust Size", "Fuel Mass", "Fuel Burn Rate"]
        for i, value in enumerate(reqAttributes):
            if value == 0:          # Ensures none of the required inputs equal to 0
                self.errorLabel.config(text=f"Missing Parameter: {reqParameters[i]}")
                return  # Prevents simulation from running when inputs are invalid
            elif value < 0:         # Ensures none of the required inputs are negative
                self.errorLabel.config(text="All values must be greater than 0")
                return  # Prevents simulation from running when inputs are invalid

        # Passes all user inputs into the simulation object and starts the simulation
        self.simulation.getRocketParameters(rocketMass, rocketHeight, rocketDiameter, thrustSize, fuelMass,
                                            fuelBurnRate, launchAngle, windSpeed, dragSize, self.airResistanceVar.get(),
                                            self.windDirectionVar.get())
        self.simulation.startSim()

    def closeApp(self):
        self.simulation.running = False
        plt.close("all")
        self.root.quit()
        self.root.destroy()


class Rocket:       # Builds rocket class for all parameters relating to the rocket
    def __init__(self, mass, diameter, height, startFuelMass, fuelBurnRate, thrustSize):
        self.rocketMass = mass
        self.rocketDiameter = diameter
        self.rocketHeight = height
        self.startFuelMass = startFuelMass
        self.fuelBurnRate = fuelBurnRate
        self.thrustSize = thrustSize
        self.surfaceArea = 0
        self.noseConeArea = 0

    def getSurfaceArea(self):   # Calculates surface area of the rocket
        radius = self.rocketDiameter / 2
        height = self.rocketHeight
        self.surfaceArea = PI * (radius ** 2) + 2 * PI * radius * (height - 4 * radius) + PI * radius * (
                    5 * radius ** 2) ** 0.5
        self.noseConeArea = PI * radius * (5 * radius ** 2) ** 0.5


class LaunchConditions:     # Builds a class for all parameters relating to launch conditions
    def __init__(self, angle, airResistance, drag, windSpeed, windDirection):
        self.launchAngle = angle
        self.airResistance = airResistance
        self.dragSize = drag
        self.windSpeed = windSpeed
        self.windDirection = windDirection
        self.temperature = TEMP_AT_SEA_LEVEL
        self.pressure = PRESSURE_AT_SEA_LEVEL
        self.airDensity = 0

    def setSurfaceTemp(self):       # Sets the initial temperature of the simulation to the temperature at sea level
        self.temperature = TEMP_AT_SEA_LEVEL

    def setSurfacePressure(self):   # Sets the initial pressure of the simulation to the pressure at sea level
        self.pressure = PRESSURE_AT_SEA_LEVEL


class Simulation(Rocket, LaunchConditions):     # Builds Simulation class that inherits from Rocket and LaunchConditions classes
    def __init__(self, rocketDesigner):
        self.rocketDesigner = rocketDesigner        # Allows simulation class to access attributes and methods in its parent class

        # Initialising all simulation variables
        self.rocketMass = 0
        self.rocketHeight = 0
        self.rocketDiameter = 0
        self.thrustSize = 0
        self.startFuelMass = 0
        self.fuelBurnRate = 0
        self.launchAngle = 0
        self.windSpeed = 0
        self.dragSize = 0
        self.airResistance = False
        self.windDirection = True
        self.running = False
        self.closing = False
        self.time = 0
        self.timeIncrement = 0.1    # Determines accuracy of simulation - lower increment is more accurate but more computationally demanding
        self.timeList = [0]
        self.fuelMass = 0
        self.totalMass = 0
        self.vertAccel = 0
        self.vertAccelList = [0]
        self.horzAccel = 0
        self.horzAccelList = [0]
        self.vertVel = 0
        self.vertVelList = [0]
        self.horzVel = 0
        self.horzVelList = [0]
        self.velocity = 0
        self.speedList = [0]
        self.directionMotion = 0
        self.altitude = 0
        self.altList = [0]
        self.max_alt = 0
        self.range = 0
        self.rangeList = [0]
        self.simWindow = None
        self.graph = None

    def startSim(self):
        self.running = True
        self.closing = False
        self.resetSim()     # Ensures that if a previous simulation had been completed, all simulation variables are reset
        self.getRocketWeight()      # Calculates weight of the rocket
        self.getLaunchAngleRad()    # Converts the input launch angle from degrees to radians for later trigonometric use
        self.directionMotion = self.launchAngle     # Sets the initial direction of motion to the launch angle
        if self.validateThrust():       # Ensures vertical component of the thrust is large enough for rocket to launch
            self.getSurfaceArea()
            self.simWindow = SimWindow(self.rocketDesigner.root, self)      # Creates the Simulation Window
            self.graph = Graph(self.simWindow.graphFrame, self)             # Creates the graph in the Simulation Window to plot the trajectory

            # Ensure Simulation Window has been built correctly
            self.simWindow.simWindow.update_idletasks()
            self.simWindow.simWindow.update()

            self.totalMass = self.rocketMass + self.fuelMass    # Calculates total mass of rocket system
            while self.running and KARMAN_LINE_ALTITUDE >= self.altitude >= 0:      # Ensures simulation only runs when rocket is within the valid altitude range
                self.getFuelMass()
                self.getRocketWeight()
                self.getTemperature()
                self.getPressure()
                self.getAirDensity()
                self.getDragForce()
                self.getWindForce()
                self.getResultantVertical()
                self.getResultantHorizontal()
                self.getVertAccel()
                self.getHorzAccel()
                self.getVertVel()
                self.getHorzVel()
                self.getSpeed()
                self.getChangeAltitude()
                self.getAltitude()
                self.getChangeRange()
                self.getRange()
                self.getDirectionMotion()
                self.graph.plotTrajectory()     # Plots newly calculated altitude and range onto the graph
                self.time += self.timeIncrement
                self.timeList.append(self.time)     # Increments total time and appends the new time to a list for future graph plotting and flight stats
                self.rocketDesigner.root.update()       # Ensures both windows stay functional during simulation and to allow graph to redraw
                t.sleep(0.01)       # Pauses sim for a short while to allow trajectory to be drawn at a reasonable speed
            self.running = False
            self.simWindow.enableComponentsOnceSimEnds()        # Enables different graphs to be plotted only once simulation has ended
            self.simWindow.displayStats()       # Displays launch statistics
            print(f'Rocket Mass: {self.rocketMass}')
            print(f'Thrust: {self.thrustSize}')
            if self.closing and self.simWindow.simWindow.winfo_exists():        # Prevents errors from closing the simulation window mid-launch, such as trying to access widgets that no longer exist
                self.simWindow.simWindow.destroy()

    def getRocketParameters(self, rocketMass, rocketHeight, rocketDiameter, thrustSize, fuelMass, fuelBurnRate,
                            launchAngle, windSpeed, dragSize, airResistance, windDirection):
        self.rocketMass = rocketMass
        self.rocketHeight = rocketHeight
        self.rocketDiameter = rocketDiameter
        self.thrustSize = thrustSize
        self.startFuelMass = fuelMass
        self.fuelBurnRate = fuelBurnRate
        self.launchAngle = launchAngle
        self.windSpeed = windSpeed
        self.dragSize = dragSize
        self.airResistance = airResistance
        self.windDirection = windDirection

    def validateThrust(self):
        reqThrustVert = 1.2*self.getRocketWeight()      # Ensures thrust is at least large enough for rocket to launch
        thrustVert = self.thrustSize * m.sin(self.thrustAngle)
        minThrust = reqThrustVert / m.sin(self.thrustAngle)
        if thrustVert <= reqThrustVert:
            self.rocketDesigner.errorLabel.config(text=f"Thrust is too small! (min {m.ceil(minThrust)}N)")
            return False
        return True

    def resetSim(self):
        self.time = 0
        self.timeList = [0]
        self.fuelMass = 0
        self.totalMass = 0
        self.vertAccel = 0
        self.horzAccel = 0
        self.vertVel = 0
        self.horzVel = 0
        self.directionMotion = 0
        self.altitude = 0
        self.range = 0
        self.altList = [0]
        self.rangeList = [0]
        self.vertVelList = [0]
        self.horzVelList = [0]
        self.speedList = [0]
        self.vertAccelList = [0]
        self.horzAccelList = [0]

    def getLaunchAngleRad(self):
        self.launchAngle = m.radians(self.launchAngle)
        self.thrustAngle = self.launchAngle

    def getFuelMass(self):
        self.burnOutTime = self.startFuelMass * 60 / self.fuelBurnRate
        if self.time <= self.burnOutTime:
            self.fuelMass = self.startFuelMass - self.fuelBurnRate * (self.time / 60)
        else:
            self.fuelMass = 0

    def getRocketWeight(self):
        altitude = RADIUS_EARTH + self.altitude
        self.totalMass = self.rocketMass + self.fuelMass
        rocketWeight = (GRAVITATIONAL_CONSTANT * self.totalMass * MASS_EARTH) / altitude ** 2
        return rocketWeight

    def getTemperature(self):
        self.temperature = TEMP_AT_SEA_LEVEL - (0.65 / 100) * self.altitude

    def getPressure(self):
        if self.altitude > 40000:
            self.pressure = 0
        else:
            self.pressure = PRESSURE_AT_SEA_LEVEL * m.exp(-(SURFACE_FIELD_STRENGTH * MOLAR_MASS_DRY_AIR * self.altitude)
                                                      /(UNIVERSAL_GAS_CONSTANT * self.temperature))

    def getAirDensity(self):
        self.airDensity = self.pressure / (SPECIFIC_GAS_CONSTANT * self.temperature)

    def getDragForce(self):
        velocity = m.hypot(self.horzVel, self.vertVel)
        if self.airResistance:
            dragForce = 0.5 * self.dragSize * 0.1 * self.noseConeArea * self.airDensity * velocity ** 2
        else:
            dragForce = 0
        return dragForce

    def getWindForce(self):
        if not self.windDirection:
            self.windSpeed = -abs(self.windSpeed)
        relativeSpeed = self.horzVel - self.windSpeed
        if self.airResistance and self.windSpeed != 0:
            windForce = 0.5 * self.dragSize * 0.1 * (self.surfaceArea*m.sin(self.directionMotion)) * self.airDensity * abs(relativeSpeed) * relativeSpeed
        else:
            windForce = 0
        return windForce

    def getResultantVertical(self):
        weight = self.getRocketWeight()
        thrustTime = self.startFuelMass * 60 / self.fuelBurnRate
        if self.time <= thrustTime:
            thrustVert = self.thrustSize * m.sin(self.thrustAngle)
        else:
            thrustVert = 0
        dragForce = self.getDragForce()
        dragVert = dragForce * m.sin(self.directionMotion)
        resultantVert = thrustVert - weight - dragVert
        return resultantVert

    def getResultantHorizontal(self):
        thrustTime = self.startFuelMass * 60 / self.fuelBurnRate
        if self.time <= thrustTime:
            thrustHorz = self.thrustSize * m.cos(self.thrustAngle)
        else:
            thrustHorz = 0
        dragForce = self.getDragForce()
        dragHorz = dragForce * m.cos(self.directionMotion)
        windForce = self.getWindForce()
        resultantHorz = thrustHorz - dragHorz- windForce
        return resultantHorz

    def getVertAccel(self):
        resultantVert = self.getResultantVertical()
        self.vertAccel = resultantVert / self.totalMass
        self.vertAccelList.append(self.vertAccel)

    def getHorzAccel(self):
        resultantHorz = self.getResultantHorizontal()
        self.horzAccel = resultantHorz / self.totalMass
        self.horzAccelList.append(self.horzAccel)

    def getChangeAltitude(self):
        altChange = self.vertVel * self.timeIncrement + 0.5 * self.vertAccel * self.timeIncrement ** 2
        return altChange

    def getAltitude(self):
        altChange = self.getChangeAltitude()
        self.altitude += altChange
        self.altList.append(self.altitude)

    def getChangeRange(self):
        rangeChange = self.horzVel * self.timeIncrement + 0.5 * self.horzAccel * self.timeIncrement ** 2
        return rangeChange

    def getRange(self):
        rangeChange = self.getChangeRange()
        self.range += rangeChange
        self.rangeList.append(self.range)

    def getVertVel(self):
        self.vertVel += self.vertAccel * self.timeIncrement
        self.vertVelList.append(self.vertVel)

    def getHorzVel(self):
        self.horzVel += self.horzAccel * self.timeIncrement
        self.horzVelList.append(self.horzVel)

    def getSpeed(self):
        self.speed = m.hypot(self.horzVel, self.vertVel)
        self.speedList.append(self.speed)

    def getDirectionMotion(self):
        self.directionMotion = m.atan2(self.vertVel, self.horzVel)      # Prevents divide by zero errors if horizontal velocity is 0

class Graph:        # Creates a graph class
    def __init__(self, parent, sim):
        self.sim = sim      # Allows graph to access data from simulation class
        # Creates a figure and axis for the initial trajectory graph
        self.fig, self.ax = plt.subplots()
        self.fig.subplots_adjust(left=0.1, right=0.98, bottom=0.08, top=0.95)
        self.graph, = self.ax.plot(self.sim.rangeList, self.sim.altList)
        self.ax.set_ylim(bottom=0)
        self.ax.set_xlim(left=0)
        self.ax.set_xlabel("Range (m)")
        self.ax.set_ylabel("Altitude (m)")
        self.ax.grid()
        # Embeds the graph within the simulation window
        self.canvas = FigureCanvasTkAgg(self.fig, master=parent)
        self.canvas.get_tk_widget().config(width=1080, height=720)
        self.canvas.get_tk_widget().pack(padx=10)


    def plotTrajectory(self):
        if self.sim.running:
            self.graph.set_data(self.sim.rangeList, self.sim.altList)
            self.setLimitsTrajectory()
            self.canvas.draw()

    def setLimitsTrajectory(self):
        self.max_range = max(self.sim.rangeList)
        self.max_alt = max(self.sim.altList)
        if self.max_range < 10 ** (-6):     # Prevents float  errors for when rocket is launched almost horizontally
            self.ax.set_xlim(-1, 1)
        else:
            self.ax.set_xlim(0, 1.1 * self.max_range)
        if self.max_alt < 10 ** (-6):       # Prevents float  errors for when rocket is launched almost vertically
            self.ax.set_ylim(0, 1)
        elif self.max_alt > KARMAN_LINE_ALTITUDE:       # Provide comfortable distance between trajectory line and upper limit of graph
            self.ax.set_ylim(0, 1.1 * KARMAN_LINE_ALTITUDE)
        else:
            self.ax.set_ylim(0, 1.1 * self.max_alt)

    def redrawGraph(self):
        if not self.sim.running:        # Prevents user-made changes being made to the graph during the simulation
            self.ax.clear()
            mode = self.sim.simWindow.graphToPlotVar.get()      # Gets the value corresponding to the graphs to be plotted
            if mode == 1:       # Plots trajectory again
                self.ax.plot(self.sim.rangeList, self.sim.altList)
                self.ax.set_xlabel("Range (m)")
                self.ax.set_ylabel("Altitude (m)")
                self.setLimitsTrajectory()
            else:
                self.ax.set_xlabel("Time (s)")      # All other graph have time on the x-axis
                if self.sim.simWindow.displacementVar.get():
                    if mode == 2:       # Checks whether to plot against vertical or horizontal displacement
                        self.ax.plot(self.sim.timeList, self.sim.altList, label="Vertical Displacement")
                        self.ax.set_ylabel("Altitude (m)")
                    else:
                        self.ax.plot(self.sim.timeList, self.sim.rangeList, label="Horizontal Displacement")
                        self.ax.set_ylabel("Range (m)")
                if self.sim.simWindow.velocityVar.get():
                    if mode == 2:       # Checks whether to plot against vertical or horizontal velocity
                        self.ax.plot(self.sim.timeList, self.sim.vertVelList, label="Vertical Velocity")
                    else:
                        self.ax.plot(self.sim.timeList, self.sim.horzVelList, label="Horizontal Velocity")
                    self.ax.set_ylabel("Velocity (m/s)")
                if self.sim.simWindow.accelerationVar.get():
                    if mode == 2:       # Checks whether to plot against vertical or horizontal acceleration
                        self.ax.plot(self.sim.timeList, self.sim.vertAccelList, label="Vertical Acceleration")
                    else:
                        self.ax.plot(self.sim.timeList, self.sim.horzAccelList, label="Horizontal Acceleration")
                    self.ax.set_ylabel("Acceleration (m/s²)")
            if abs(m.cos(self.sim.launchAngle)) < 10 ** (-6) and mode == 3:     # Prevents float errors if launch angle is very small which can skew the graphs for horizontal components
                self.ax.set_ylim(-1, 1)
            self.ax.set_xlim(left=0)
            self.ax.axhline(0, color="black", lw=1)     # Adds a line along the x-axis for easier graph analysis
            self.ax.grid()
            if len(self.ax.lines) > 1 and mode != 1:       # Adds a legend only when several graphs have been drawn
                self.ax.legend(loc="upper right")
            self.canvas.draw()

class SimWindow:        # Building class for the simulation window
    def __init__(self, root, sim):
        self.simulation = sim       # Allows UI to get information from the simulation
        self.rocketDesigner = sim.rocketDesigner    # Allows fonts used in Rocket Design window to be used here
        self.simWindow = Toplevel(root)
        self.simWindow.title("Simulation Results")
        self.simWindow.geometry("1440x840")
        self.simWindow.protocol("WM_DELETE_WINDOW", self.stopSimulation)        # Ensures simulation ends when Simulation Window is closed
        # Initialises variables to determine which graph is to be plotted
        self.graphToPlotVar = IntVar(value=1)
        self.displacementVar = BooleanVar()
        self.velocityVar = BooleanVar()
        self.accelerationVar = BooleanVar()

        # Frame for 'New Launch' and 'Save Graph' buttons
        buttonsFrame = Frame(self.simWindow)
        buttonsFrame.pack(pady=10)

        newLaunchButton = Button(buttonsFrame, text="New Launch", command=self.stopSimulation)
        newLaunchButton.pack(side=LEFT)

        saveGraphButton = Button(buttonsFrame, text="Save Graph", command=self.saveGraph)
        saveGraphButton.pack(side=LEFT)

        # Frame containing graph and launch statistics/graph plotting options
        self.middleFrame = Frame(self.simWindow, pady=10)
        self.middleFrame.pack()

        # Frame for Graph
        self.graphFrame = Frame(self.middleFrame)
        self.graphFrame.pack(side=LEFT)

        # Frame for graph plotting and launch stats
        rightFrame = Frame(self.middleFrame, width=360)
        rightFrame.pack()

        # Frame for graph plotting
        plotGraphsFrame = Frame(rightFrame, pady=50)
        plotGraphsFrame.pack()

        # Frame for launch stats
        launchStatsFrame = Frame(rightFrame, bg="#D3D3D3", padx=10, pady=15, borderwidth=1)
        launchStatsFrame.pack(pady=20)

        # Heading for graph plotting
        graphsToPlotLabel = Label(plotGraphsFrame, text="Choose graphs to plot:", font=self.rocketDesigner.labelFont)
        graphsToPlotLabel.pack()

        # Trajectory Plot Button
        trajectoryCheck = Radiobutton(plotGraphsFrame, text="Trajectory", font=self.rocketDesigner.labelFont, value=1,
                                      variable=self.graphToPlotVar, command=self.setStateChecks)
        trajectoryCheck.pack()

        # Vertical Components Button
        self.vertComponentsCheck = Radiobutton(plotGraphsFrame, text="Vertical Components",
                                               font=self.rocketDesigner.labelFont, value=2,
                                               variable=self.graphToPlotVar, state=DISABLED,
                                               command=self.setStateChecks)
        self.vertComponentsCheck.pack()

        # Horizontal Components Button
        self.horzComponentsCheck = Radiobutton(plotGraphsFrame, text="Horizontal Components",
                                               font=self.rocketDesigner.labelFont, value=3,
                                               variable=self.graphToPlotVar, state=DISABLED,
                                               command=self.setStateChecks)
        self.horzComponentsCheck.pack()

        # Displacement-Time Checkbutton
        self.displacementTimeCheck = Checkbutton(plotGraphsFrame, text="Displacement-Time",
                                                 font=self.rocketDesigner.smallerFont, variable=self.displacementVar,
                                                 command=self.redrawGraph, state=DISABLED)
        self.displacementTimeCheck.pack()

        # Velocity-Time Checkbutton
        self.velTimeCheck = Checkbutton(plotGraphsFrame, text="Velocity-Time", font=self.rocketDesigner.smallerFont,
                                        variable=self.velocityVar, command=self.redrawGraph, state=DISABLED)
        self.velTimeCheck.pack()

        # Acceleration-Time Checkbutton
        self.accelTimeCheck = Checkbutton(plotGraphsFrame, text="Acceleration-Time",
                                          font=self.rocketDesigner.smallerFont, variable=self.accelerationVar,
                                          command=self.redrawGraph, state=DISABLED)
        self.accelTimeCheck.pack()

        # Launch Stats Heading
        launchStatsLabel = Label(launchStatsFrame, text="Launch Statistics", font=self.rocketDesigner.labelFont,
                                 bg="#D3D3D3")
        launchStatsLabel.pack()

        # Maximum Altitude Display
        self.maxAltLabel = Label(launchStatsFrame, text="Maximum Altitude: Calculating...",
                                 font=self.rocketDesigner.smallerFont,
                                 bg="#D3D3D3")
        self.maxAltLabel.pack()

        # Range Display
        self.rangeLabel = Label(launchStatsFrame, text="Range: Calculating...", font=self.rocketDesigner.smallerFont,
                                bg="#D3D3D3")
        self.rangeLabel.pack()

        # Maximum Speed Display
        self.maxSpeedLabel = Label(launchStatsFrame, text="Maximum Speed: Calculating...",
                                 font=self.rocketDesigner.smallerFont,
                                 bg="#D3D3D3")
        self.maxSpeedLabel.pack()

        # Total Simulation Time Label
        self.totalTimeLabel = Label(launchStatsFrame, text="Total Time: Calculating...",
                                    font=self.rocketDesigner.smallerFont,
                                    bg="#D3D3D3")
        self.totalTimeLabel.pack()

        # Time until Burnout Label
        self.burnoutTimeLabel = Label(launchStatsFrame, text="Burnout Time: Calculating...",
                                      font=self.rocketDesigner.smallerFont,
                                      bg="#D3D3D3")
        self.burnoutTimeLabel.pack()

    def redrawGraph(self):      # Ensures graph is only redrawn if a Graph object exists
        if self.simulation.graph:
            self.simulation.graph.redrawGraph()

    def stopSimulation(self):
        if self.simulation.running:     # Sets running and closing to their respective values to prevent errors when closing the sim window mid-simulation
            self.simulation.running = False
            self.simulation.closing = True
        else:       # Closes normally otherwise
            if self.simWindow.winfo_exists():
                self.simWindow.destroy()

    def enableComponentsOnceSimEnds(self):
        self.vertComponentsCheck.config(state=ACTIVE)
        self.horzComponentsCheck.config(state=ACTIVE)

    def setStateChecks(self):
        if self.graphToPlotVar.get() == 1:      # Clears all check buttons if trajectory is the current graph selected
            self.displacementTimeCheck.deselect()
            self.velTimeCheck.deselect()
            self.accelTimeCheck.deselect()
            self.displacementTimeCheck.config(state=DISABLED)       # Disables the selection of check buttons too
            self.velTimeCheck.config(state=DISABLED)
            self.accelTimeCheck.config(state=DISABLED)
        else:
            self.displacementTimeCheck.config(state=ACTIVE)
            self.velTimeCheck.config(state=ACTIVE)
            self.accelTimeCheck.config(state=ACTIVE)
        self.simulation.graph.redrawGraph()

    def displayMaxAlt(self):
        roundedMaxAlt = round(self.simulation.graph.max_alt, 2)
        if roundedMaxAlt >= KARMAN_LINE_ALTITUDE:
            self.maxAltLabel.config(text=f"Maximum Altitude: {100000}m")
        else:
            self.maxAltLabel.config(text=f"Maximum Altitude: {roundedMaxAlt}m")

    def displayRange(self):
        range = round(self.simulation.range, 2)
        self.rangeLabel.config(text=f"Range: {range}m")

    def displayMaxSpeed(self):
        maxSpeed = max(self.simulation.speedList)
        roundedMaxSpeed = round(maxSpeed, 2)
        self.maxSpeedLabel.config(text=f"Maximum Speed: {roundedMaxSpeed}m/s")

    def displayTotalTime(self):
        totalTime = round(self.simulation.time, 2)
        self.totalTimeLabel.config(text=f"Total Time: {totalTime}s")

    def displayBurnoutTime(self):
        if self.simulation.time <= self.simulation.burnOutTime:
            burnoutTime = "N/A"
            self.burnoutTimeLabel.config(text=f"Burnout Time: {burnoutTime}")
        else:
            burnoutTime = self.simulation.startFuelMass * 60 / self.simulation.fuelBurnRate
            roundedBurnoutTime = round(burnoutTime, 2)
            self.burnoutTimeLabel.config(text=f"Burnout Time: {roundedBurnoutTime}s")

    def displayStats(self):     # Display all launch stats
        self.displayMaxAlt()
        self.displayRange()
        self.displayMaxSpeed()
        self.displayTotalTime()
        self.displayBurnoutTime()

    def saveGraph(self):
        timestamp = dt.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")     # Gets the current date and time for timestamping a graph - otherwise graphs would overwrite each other
        plt.savefig(f"launch_results_{timestamp}.png")      # Saves graph in the form of a png


if __name__ == "__main__":      # Runs the code
    app = RocketDesigner()
    app.root.mainloop()
