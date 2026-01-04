# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       grace.shen                                                   #
# 	Created:      1/4/2026, 10:23:10 AM                                        #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# Library imports
from vex import *

brain = Brain()
controller = Controller()

left_motor_one= Motor(Ports.PORT12, GearSetting.RATIO_18_1, False)
left_motor_two= Motor(Ports.PORT13, GearSetting.RATIO_18_1, False)
left_motor_three = Motor(Ports.PORT14, GearSetting.RATIO_18_1, False)
right_motor_one= Motor(Ports.PORT17, GearSetting.RATIO_18_1, False)
right_motor_two= Motor(Ports.PORT18, GearSetting.RATIO_18_1, False)
right_motor_three = Motor(Ports.PORT19, GearSetting.RATIO_18_1, False)

left_motors = MotorGroup(left_motor_one, left_motor_two, left_motor_three)
right_motors = MotorGroup(right_motor_one, right_motor_two, right_motor_three)

bottom_intake = Motor(Ports.PORT5, GearSetting.RATIO_18_1, False)
top_intake = Motor(Ports.PORT4, GearSetting.RATIO_18_1, False)

solenoidA = DigitalOut(brain.three_wire_port.a)
solenoidB = DigitalOut(brain.three_wire_port.b)

def autonomous():
    brain.screen.clear_screen()
    brain.screen.print("autonomous code")
    # place automonous code here

def user_control():
    loaderDown = False
    loaderDown2 = False

    brain.screen.clear_screen()
    brain.screen.print("driver control")
    # place driver control in this while loop
    while True:
        # arcade drive
        forward = controller.axis1.position()
        turn = controller.axis3.position()

        left_motors.spin(DirectionType.REVERSE, forward + turn, VelocityUnits.PERCENT)
        right_motors.spin(DirectionType.REVERSE, forward - turn, VelocityUnits.PERCENT)

        # intakes and pneumatics
        direction = DirectionType.FORWARD
        direction2 = DirectionType.FORWARD
        top_speed = 0
        bottom_speed = 0

        if controller.buttonR2.pressing():
            direction = DirectionType.FORWARD
            # direction2 = DirectionType.FORWARD
            # bottom_speed = 100
            top_speed = 100
        elif controller.buttonR1.pressing():
            direction = DirectionType.REVERSE
            # direction2 = DirectionType.REVERSE
            top_speed = 100
            # bottom_speed = 100
        elif controller.buttonL2.pressing():
            direction2 = DirectionType.FORWARD
            bottom_speed = 100
        elif controller.buttonL1.pressing():
            direction2 = DirectionType.REVERSE
            bottom_speed = 100

        bottom_intake.spin(direction2, bottom_speed, VelocityUnits.PERCENT)
        top_intake.spin(direction, top_speed, VelocityUnits.PERCENT)

        if controller.buttonA.pressing():
            loaderDown = not loaderDown
            solenoidA.set(loaderDown)
            while controller.buttonB.pressing():
                wait(10, MSEC)
        if controller.buttonB.pressing():
            loaderDown2 = not loaderDown2
            solenoidB.set(loaderDown2)
            while controller.buttonX.pressing():
                wait(10, MSEC)

        wait(20, MSEC)

# create competition instance
comp = Competition(user_control, autonomous)

# actions to do when the program starts
brain.screen.clear_screen()