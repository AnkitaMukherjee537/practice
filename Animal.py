class Animal:

    leg=4
    eye=2
    def __init__(self, name, colour):
        self.name=name
        self.colour=colour

    def log(self):
        print(self.name)
        print(self.colour)
        print(self.leg)
        print(self.eye)
Animal1=Animal("Dog", "Black")
Animal2=Animal("Cat", "White")
Animal1.log()
Animal2.log()
