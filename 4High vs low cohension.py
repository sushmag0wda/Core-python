#High vs. Low Cohesion
'''🔹 What is Cohesion?

"Cohesion" refers to how closely related the parts of a single class or module are.

A well-designed class should have high cohesion.

📊 Types of Cohesion
Type	                        Description
HCP (High Cohesional Program)	Properties and behaviors (methods) are directly related to the object. This is a sign of good design.
LCP (Low Cohesional Program)	Contents are not related to the object or each other. Makes code harder to maintain.
'''
# ✅ Example 1: High Cohesion (Ball)

# Everything inside this class describes a physical ball.

class Ball:

    # Properties (Attributes)
    color = "Red"
    cost = 200
    brand = "NIKE"

    # Behaviors (Methods)
    def rotate():
        print("Ball is rotating")

    def bounce():
        print("Ball is bouncing")

# ✔ This is High Cohesion because all properties and behaviors are related to a Ball.

# ✅ Example 2: High Cohesion (Student)

# Everything inside describes a student’s data and actions.

class Student:

    # Properties
    name = "Rama"
    age = 21
    height = 5.8
    mob = 9988

    # Behaviors
    def eat():
        print("Student is eating")

    def study():
        print("Student is studying")

# ✔ This is also High Cohesion because all elements describe a Student.

# ❌ Example 3: Low Cohesion (Demo)

# This class contains random variables and functions with no clear relationship.

class Demo:

    a = 10
    b = 20
    c = 30

    def fun1():
        pass

    def fun2():
        pass

'''✘ This is Low Cohesion because the variables and methods are unrelated.

📌 Final Note

Example 1 and Example 2 are HCP (High Cohesional Programs).

Example 3 is LCP (Low Cohesional Program).'''