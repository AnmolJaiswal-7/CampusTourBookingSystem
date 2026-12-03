from system import CampusTourSystem
from data import DataManager
from pathlib import Path
from datetime import datetime

from input_utils import get_integer
from display import view_guides, view_slots

def admin_menu(system):
    while True:
        print('\n1. Add Guide\n2. Add Tour Slot\n3. View Guides\n4. View Tour Slots\n5. Back')
        choice = get_integer('Choice: ')
        try:
            if choice == 1:
                guide = system.add_guide(input('Guide name: '), input('Phone: '))
                print('Guide added. ID:', guide.id)
            elif choice == 2:
                if not system.guides:
                    print('Add a guide first.')
                    continue
                view_guides(system)
                slot = system.add_tour_slot(input('Date (DD-MM-YYYY): '), input('Time (HH:MM): '), input('Guide ID: ').strip().upper(), get_integer('Capacity: '))
                print('Slot added. ID:', slot.id)
            elif choice == 3:
                view_guides(system)
            elif choice == 4:
                view_slots(system)
            elif choice == 5:
                return
            else:
                print('Invalid choice.')
        except (ValueError, OSError) as error:
            print(error)

def visitor_menu(system):
    while True:
        print('\n1. Register\n2. View Tour Slots\n3. Book Tour\n4. Cancel Booking\n5. Back')
        choice = get_integer('Choice: ')
        try:
            if choice == 1:
                visitor = system.register_visitor(input('Name: '), input('Phone: '), input('Email: '))
                print('Registered. Visitor ID:', visitor.id)
            elif choice == 2:
                view_slots(system)
            elif choice == 3:
                if not system.visitors or not system.slots:
                    print('A registered visitor and a tour slot are required.')
                    continue
                view_slots(system)
                booking = system.book_tour(input('Visitor ID: ').strip().upper(), input('Slot ID: ').strip().upper(), get_integer('Group size: '))
                print('Tour booked. Booking ID:', booking.id)
            elif choice == 4:
                booking = system.cancel_booking(input('Booking ID: ').strip().upper(), input('Visitor ID: ').strip().upper())
                print('Booking cancelled. Seats restored:', booking.group_size)
            elif choice == 5:
                return
            else:
                print('Invalid choice.')
        except (ValueError, OSError) as error:
            print(error)

def main():
    system = CampusTourSystem(DataManager(Path(__file__).with_name("campus_data.json")))
    while True:
        print('\n===== CAMPUS TOUR BOOKING SYSTEM =====\n1. Admin\n2. Visitor\n3. Exit')
        choice = get_integer('Choice: ')
        if choice == 1:
            admin_menu(system)
        elif choice == 2:
            visitor_menu(system)
        elif choice == 3:
            print('Thank you!')
            return
        else:
            print('Invalid choice.')

if __name__ == '__main__':
    main()
