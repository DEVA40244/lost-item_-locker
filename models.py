class Person:
    def __init__(self, name, student_id, contact):
        self.name = name
        self.student_id = student_id
        self.contact = contact


class ItemReport(Person):  # Inheritance
    def __init__(self, item_name, date, time, location,
                 student_name, student_id, contact_detail, status):
        super().__init__(student_name, student_id, contact_detail)

        self.item_name = item_name
        self.date = date
        self.time = time
        self.location = location
        self.status = status

    def to_list(self):
        return [self.item_name, self.date, self.time, self.location,
                self.name, self.student_id, self.contact, self.status]

    def __str__(self):
        return f"[{self.status.upper()}] {self.item_name} at {self.location} on {self.date} {self.time} by {self.name}"