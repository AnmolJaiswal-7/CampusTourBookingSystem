from datetime import datetime
from models import Visitor, Guide, TourSlot, Booking
from booking import BookingManager
from cancellation import CancellationManager

class CampusTourSystem:
    def __init__(self, data_manager=None):
        self.visitors = []
        self.guides = []
        self.slots = []
        self.bookings = []
        self._next_booking_id = 101
        self.booking_manager = BookingManager(self)
        self.cancellation_manager = CancellationManager(self)
        self.data_manager = data_manager
        if data_manager is not None:
            data_manager.load(self)

    def _find(self, records, record_id, label):
        for record in records:
            if record.id == record_id:
                return record
        raise ValueError(label + ' not found.')

    def register_visitor(self, name, phone, email):
        return self.booking_manager.register_visitor(name, phone, email)

    def add_guide(self, name, phone):
        guide = Guide(self._next_id(self.guides, "G"), name, phone)
        self.guides.append(guide)
        self.save()
        return guide

    def add_tour_slot(self, date, time, guide_id, capacity):
        guide = self._find(self.guides, guide_id, 'Guide')
        slot = TourSlot(self._next_id(self.slots, "T"), date, time, guide, capacity)
        if any(s.guide is guide and s.start == slot.start for s in self.slots):
            raise ValueError('Guide already assigned at this date and time.')
        self.slots.append(slot)
        self.save()
        return slot

    def book_tour(self, visitor_id, slot_id, group_size):
        return self.booking_manager.book_tour(visitor_id, slot_id, group_size)

    def cancel_booking(self, booking_id, visitor_id):
        return self.cancellation_manager.cancel_booking(booking_id, visitor_id)

    def _next_id(self, records, prefix):
        return prefix + str(max([100] + [int(r.id[1:]) for r in records]) + 1)

    def save(self):
        if self.data_manager is not None:
            self.data_manager.save(self)
