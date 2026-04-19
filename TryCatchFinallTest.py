
class TestNumberDivision:
    def __init__(self, number1, number2):
        self.number1 = number1
        self.number2 = number2

    def division(self ):
        try:
             res = self.number1 / self.number2
             print(f"Dvivio result : {res}")
        except ZeroDivisionError as error:
            print(f"Error: {error}")
        except Exception as error:
            print(f"General Error: {error}")
        finally:
            print("-----------Division operation attempted.----------------")

# Create Object happy path usecase
test = TestNumberDivision(10, 2)
test.division()

# Create Object with zero division error
test_zero_division = TestNumberDivision(10, 0)
test_zero_division.division()

# Create Object with invalid input error
test_invalid_input = TestNumberDivision(10, "a")
test_invalid_input.division()






