import unittest
from datetime import datetime, timedelta
from tempfile import TemporaryDirectory
from pathlib import Path
from system import CampusTourSystem
from data import DataManager

class Tests(unittest.TestCase):
    def setUp(self):
        self.s = CampusTourSystem()
        self.g = self.s.add_guide('Aman', '9876543210')
        self.v = self.s.register_visitor('Ravi', '9876543211', 'ravi@example.com')
        self.date = (datetime.now() + timedelta(days=2)).strftime('%d-%m-%Y')
        self.t = self.s.add_tour_slot(self.date, '13:00', self.g.id, 10)
    def test_booking_cancel(self):
        b = self.s.book_tour(self.v.id, self.t.id, 4)
        self.assertIs(b.visitor, self.v)
        self.assertIs(b.slot.guide, self.g)
        self.assertEqual(self.t.available_seats(), 6)
        self.s.cancel_booking(b.id, self.v.id)
        self.assertEqual(self.t.available_seats(), 10)
        self.assertNotEqual(b.id, self.s.book_tour(self.v.id, self.t.id, 10).id)
    def test_invalid_booking(self):
        for v,t,n in [('V999',self.t.id,1),(self.v.id,'T999',1),(self.v.id,self.t.id,0),(self.v.id,self.t.id,-1),(self.v.id,self.t.id,11)]:
            with self.assertRaises(ValueError): self.s.book_tour(v,t,n)
        self.assertEqual(self.t.available_seats(),10)
    def test_duplicate_and_cancel(self):
        b = self.s.book_tour(self.v.id,self.t.id,3)
        with self.assertRaises(ValueError): self.s.book_tour(self.v.id,self.t.id,1)
        with self.assertRaises(ValueError): self.s.cancel_booking(b.id,'V999')
        self.s.cancel_booking(b.id,self.v.id)
        with self.assertRaises(ValueError): self.s.cancel_booking(b.id,self.v.id)
    def test_registration(self):
        for n,p,e in [('', '1234567890','x@y.com'),('123','1234567890','x@y.com'),('Ravi','123','x@y.com'),('Ravi','1234567890','bad'),('Ravi','1234567890','RAVI@example.com')]:
            with self.assertRaises(ValueError): self.s.register_visitor(n,p,e)
    def test_slots(self):
        for d,t,g,c in [('31-02-2099','13:00',self.g.id,10),(self.date,'25:00',self.g.id,10),('01-01-2000','13:00',self.g.id,10),(self.date,'14:00','G999',10),(self.date,'14:00',self.g.id,0),(self.date,'13:00',self.g.id,10)]:
            with self.assertRaises(ValueError): self.s.add_tour_slot(d,t,g,c)
    def test_release_guard(self):
        with self.assertRaises(ValueError): self.t.release_seats(1)
    def test_persistence(self):
        with TemporaryDirectory() as folder:
            dm = DataManager(Path(folder)/'data.json')
            self.s.data_manager = dm
            b = self.s.book_tour(self.v.id,self.t.id,4)
            s = CampusTourSystem(dm)
            self.assertIs(s.bookings[0].slot, s.slots[0])
            self.assertEqual(s.slots[0].available_seats(),6)
            s.cancel_booking(b.id,self.v.id)
            s = CampusTourSystem(dm)
            self.assertEqual(s.slots[0].available_seats(),10)
            self.assertNotEqual(s.book_tour(self.v.id,self.t.id,1).id,b.id)
    def test_original_data(self):
        s = CampusTourSystem(DataManager(Path(__file__).with_name('campus_data.json')))
        self.assertIs(s.slots[0].guide,s.guides[0])

if __name__ == '__main__': unittest.main()
