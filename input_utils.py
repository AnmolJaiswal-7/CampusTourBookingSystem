import re
from datetime import datetime

class Validator:
    @staticmethod
    def name(value):
        value = value.strip()
        if not value or not all(c.isalpha() or c in " '-" for c in value) or not any(c.isalpha() for c in value):
            raise ValueError('Enter a valid name.')
        return value

    @staticmethod
    def email(value):
        value = value.strip().lower()
        if not re.fullmatch(r'[^\s@]+@[^\s@.]+(?:\.[^\s@.]+)+', value):
            raise ValueError('Enter a valid email address.')
        return value

    @staticmethod
    def positive_integer(value):
        if type(value) is not int or value <= 0:
            raise ValueError('Enter a positive integer.')
        return value

    @staticmethod
    def schedule(date, time, require_future=True):
        if not re.fullmatch(r'\d{2}-\d{2}-\d{4}', date) or not re.fullmatch(r'\d{2}:\d{2}', time):
            raise ValueError('Use DD-MM-YYYY and HH:MM (24-hour time).')
        try:
            result = datetime.strptime(date + ' ' + time, '%d-%m-%Y %H:%M')
        except ValueError:
            raise ValueError('Invalid date or time.') from None
        if require_future and result <= datetime.now():
            raise ValueError('Tour must be scheduled in the future.')
        return result

    @staticmethod
    def phone(value):
        value = value.strip()
        if not re.fullmatch(r'[0-9]{10}', value):
            raise ValueError('Enter a 10-digit phone number.')
        return value


def get_integer(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print('Please enter a valid integer.')

