from datetime import datetime
from models import Visitor, Booking

class BookingManager:
    def __init__(self, system):
        self.system = system

    def register_visitor(self, name, phone, email):
        visitor = Visitor(self.system._next_id(self.system.visitors, "V"), name, phone, email)
        if any(v.email == visitor.email for v in self.system.visitors):
            raise ValueError('Email already registered.')
        self.system.visitors.append(visitor)
        self.system.save()
        return visitor

    def book_tour(self, visitor_id, slot_id, group_size):
        visitor = self.system._find(self.system.visitors, visitor_id, 'Visitor')
        slot = self.system._find(self.system.slots, slot_id, 'Tour slot')
        if slot.start <= datetime.now():
            raise ValueError('This tour has already started.')
        if any(b.visitor is visitor and b.slot is slot for b in self.system.bookings):
            raise ValueError('Visitor already has a booking for this slot.')
        booking = Booking(f"B{self.system._next_booking_id}", visitor, slot, group_size)
        slot.reserve_seats(booking.group_size)
        self.system.bookings.append(booking)
        self.system._next_booking_id += 1
        self.system.save()
        return booking

