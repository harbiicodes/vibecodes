class Student:
    def __init__(self, name):
        self.name = name
        self.__scores = []

    def add_score(self, score):
        if score < 0 or score > 100:
            print(f"\t Score must be from 0 to 100. You entered: {score}")
            return False

        self.__scores.append(score)
        print(f"\n\t\t Score {score:,.2f} added.")
        return True

    def calc_avg_score(self):
        if len(self.__scores) == 0:
            print("\t\t No scores recorded yet.")
            return 0.0

        average = sum(self.__scores) / len(self.__scores)
        print(f"\t\tStudent Name: {self.name}")
        print(f"\t\tNumber of Scores: {len(self.__scores)}")
        print(f"\t\tAverage Score: {average:,.2f}")
        return average


if __name__ == "__main__":

    print("\n\n\t OOP Pillar #1 ENCAPSULATION")
    print("\n\t STUDENT SCORE RECORD")
    name = input("\tStudent name: ").strip()
    student = Student(name)

    while True:

        print("\n\t\t MENU")
        print("\t 1. Add Score")
        print("\t 2. Compute Average Score")
        print("\t 3. Exit")

        choice = input("\tChoose option 1-3: ").strip()

        if choice == "1":
            try:
                score = float(input("\n\tEnter Score (0-100): "))
                student.add_score(score)
            except ValueError:
                print("\tPlease enter valid score.")

        elif choice == "2":
            print("\n\t*** Student Average *")
            print("\t=============================")
            student.calc_avg_score()

        elif choice == "3":
            print("\n\t*** Exiting *")
            break

        else:
            print("\n\tInvalid Option. Please Choose 1, 2, or 3 only.")
