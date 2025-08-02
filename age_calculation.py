from datetime import date

class AgeCalculator:
    def __init__(self, name, birthday):
        self.name = name
        self.birthday = birthday

    def calculate(self):
        today = date.today()
        age = today.year - self.birthday.year
        if today < date(today.year, self.birthday.month, self.birthday.day):
            age -= 1
        return age

person1 = AgeCalculator("Rose", date(1990, 8, 2))
print(person1.calculate())
