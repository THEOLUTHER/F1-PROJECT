class servermystery:
    def __init__(self):
        self.suspects = ["Alex", "Sam", "Theo"]
        self.answer = "Theo"

    def introduction(self):
        print("Welcome to the last login")
        print("Someone accessed the university server")
        print("Find the person responsible")

    def investigate(self):
        print("Digital evidence")
        print("1. Server login happened at 00:14.")
        print("2. Alex´s access card was used at 23:00.")
        print("3. Theo´s laptop was connected at 00:14.")
        print("4. Sam left the building at 22:30.")

    def choose_suspect(self):
        print("Suspects:", self.suspects)

        guess = input("Who accessed the server?")

        if guess == self.answer:
            print("Case closed")
            print("You fopund the suspect")
        else:
            print("Incorrect")
            print("Suspect was Theo")

    def play(self):
        self.introduction()
        choice = input("Investigate? (yes/no):")

        if choice == "yes":
            self.investigate()
            self.choose_suspect()
        else:
            print("Investigation cancelled.")


game = servermystery()
game.play()


