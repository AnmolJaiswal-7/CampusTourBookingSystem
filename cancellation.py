from datetime import datetime
from models import Visitor, Booking

class CancellationManager:
    def __init__(self, system):
        self.system = system

    def cancel_booking(self, booking_id, visitor_id):
        booking = self.system._find(self.system.bookings, booking_id, 'Booking')
        if booking.visitor.id != visitor_id:
            raise ValueError('Booking does not belong to this visitor ID.')
        if booking.slot.start <= datetime.now():
            raise ValueError('Cannot cancel a tour that has already started.')
        booking.slot.release_seats(booking.group_size)
        self.system.bookings.remove(booking)
        self.system.save()
        return booking

