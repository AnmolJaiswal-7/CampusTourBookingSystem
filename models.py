from input_utils import Validator

class Person:
    def __init__(self, person_id, name, phone):
        self.id = person_id
        self.name = Validator.name(name)
        self.phone = Validator.phone(phone)

class Visitor(Person):
    def __init__(self, visitor_id, name, phone, email):
        super().__init__(visitor_id, name, phone)
        self.email = Validator.email(email)

class Guide(Person):
    pass

class TourSlot:
    def __init__(self, slot_id, date, time, guide, capacity, require_future=True):
        self.id = slot_id
        self.start = Validator.schedule(date, time, require_future)
        self.date = date
        self.time = time
        self.guide = guide
        self.capacity = Validator.positive_integer(capacity)
        self.__booked = 0

    def available_seats(self):
        return self.capacity - self.__booked

    def reserve_seats(self, count):
        Validator.positive_integer(count)
        if count > self.available_seats():
            raise ValueError('Not enough seats available.')
        self.__booked += count

    def release_seats(self, count):
        Validator.positive_integer(count)
        if count > self.__booked:
            raise ValueError('Cannot release more seats than booked.')
        self.__booked -= count

class Booking:
    def __init__(self, booking_id, visitor, slot, group_size):
        self.id = booking_id
        self.visitor = visitor
        self.slot = slot
        self.group_size = Validator.positive_integer(group_size)
