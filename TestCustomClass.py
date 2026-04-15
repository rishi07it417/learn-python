# Define class
class computer:
    def compute(self):
        print("computer compute")

class laptop(computer):
    def compute(self):
        print("laptop compute")


# Create Object
comp = computer()
lap = laptop()

# Execute
comp.compute()
lap.compute()