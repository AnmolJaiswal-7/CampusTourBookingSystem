import json
from pathlib import Path
from models import Visitor, Guide, TourSlot, Booking


class DataManager:
    def __init__(self, path):
        self.path = Path(path)

    def load(self, system):
        if not self.path.exists():
            return
        data = json.loads(self.path.read_text(encoding='utf-8'))
        for v in data['visitors']:
            system.visitors.append(Visitor(v['id'], v['name'], v['phone'], v['email']))
        for g in data['guides']:
            system.guides.append(Guide(g['id'], g['name'], g['phone']))
        for t in data['slots']:
            guide = system._find(system.guides, t['guide_id'], 'Guide')
            system.slots.append(TourSlot(t['id'], t['date'], t['time'], guide, t['capacity'], require_future=False))
        for b in data['bookings']:
            visitor = system._find(system.visitors, b['visitor_id'], 'Visitor')
            slot = system._find(system.slots, b['slot_id'], 'Slot')
            booking = Booking(b['id'], visitor, slot, b['group_size'])
            slot.reserve_seats(booking.group_size)
            system.bookings.append(booking)
        system._next_booking_id = max(data.get('next_booking_id', 101), max([100] + [int(b.id[1:]) for b in system.bookings]) + 1)

    def save(self, system):
        data = {
            'visitors': [vars(v) for v in system.visitors],
            'guides': [vars(g) for g in system.guides],
            'slots': [{'id': t.id, 'date': t.date, 'time': t.time, 'guide_id': t.guide.id, 'capacity': t.capacity, 'booked': t.capacity - t.available_seats()} for t in system.slots],
            'bookings': [{'id': b.id, 'visitor_id': b.visitor.id, 'slot_id': b.slot.id, 'group_size': b.group_size} for b in system.bookings],
            'next_booking_id': system._next_booking_id,
        }
        temp = self.path.with_suffix('.tmp')
        temp.write_text(json.dumps(data, indent=4), encoding='utf-8')
        temp.replace(self.path)
