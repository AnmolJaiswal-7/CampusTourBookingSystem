from datetime import datetime

def view_guides(system):
    if not system.guides:
        print('No guides available.')
    for guide in system.guides:
        print(f'{guide.id}: {guide.name}')

def view_slots(system):
    if not system.slots:
        print('No tour slots available.')
    for slot in system.slots:
        status = 'Past' if slot.start <= datetime.now() else ('Full' if slot.available_seats() == 0 else 'Open')
        print(f'{slot.id}: {slot.date} {slot.time} | Guide: {slot.guide.name} | Seats: {slot.available_seats()}/{slot.capacity} | {status}')

