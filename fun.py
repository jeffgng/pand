class car:
    def __init__(self):
        self.model=""
        self.color=""
    def startEngine(self):
        print(f"{self.model} engine started")
    def stopEngine(self):
        print(f"{self.model} engine stopped")


if __name__=="__main__":
    myCar=car()
    myCar.color="red"
    myCar.model="Toyota"

    print("My car color is:", myCar.color)
    myCar.startEngine()
    myCar.stopEngine()