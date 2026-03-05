class QuickCalc:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

class CalculatorApp:
    def __init__(self):
        self.calc = QuickCalc()
        self.display = "0"
        self.current_op = None
        self.stored_val = 0

    def input(self, value):
        if value.upper() == "C":
            self.display = "0"
            self.current_op = None
            self.stored_val = 0
        elif value in ["+", "-", "*", "/"]:
            self.current_op = value
            self.stored_val = float(self.display)
            self.display = "0"
        elif value == "=":
            current_val = float(self.display)
            try:
                if self.current_op == "+":
                    self.display = str(self.calc.add(self.stored_val, current_val))
                elif self.current_op == "-":
                    self.display = str(self.calc.subtract(self.stored_val, current_val))
                elif self.current_op == "*":
                    self.display = str(self.calc.multiply(self.stored_val, current_val))
                elif self.current_op == "/":
                    self.display = str(self.calc.divide(self.stored_val, current_val))
            except ValueError:
                self.display = "Erreur"
            self.current_op = None
        else:
            if self.display == "0" or self.display == "Erreur":
                self.display = str(value)
            else:
                self.display += str(value)

if __name__ == "__main__":
    app = CalculatorApp()
    print("Instructions :")
    print("- Tapez un nombre, puis Entrée")
    print("- Tapez un opérateur (+, -, *, /), puis Entrée")
    print("- Tapez un autre nombre, puis Entrée")
    print("- Tapez '=' pour voir le résultat")
    print("- Tapez 'C' pour remettre à zéro")
    print("- Tapez 'q' pour quitter\n")

    while True:
        print(f"\n[ ÉCRAN : {app.display} ]")
        user_input = input("-> ").strip()

        if user_input.lower() == 'q':
            break
            
        if user_input.upper() == 'C':
            app.input('C')
            continue
            
        if user_input in ['+', '-', '*', '/', '=']:
            app.input(user_input)
        else:
            try:
                float(user_input)
                app.input(user_input)
            except ValueError:
                print("Erreur : Entrée invalide.")