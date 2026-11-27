
from drivers.booking_driver import BookingDriver

# Tests a nomral, valid booking can work
def test_AT01_successful_booking():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_succeeded() is True
    assert driver.remaining_seats() == 18

# Tests customers of age 13 and over are accepted
def test_AT02_minimum_customer_age():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 13)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_succeeded() is True
    assert driver.remaining_seats() == 19

# Test to confirm seats cannot be double booked
def test_AT03_booking_all_available_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 5)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(5)

    # Then
    assert driver.booking_succeeded() is True
    assert driver.remaining_seats() == 0

# Customers under 13 are rejected from purchases
def test_AT04_underage_customer():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 12)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == (
        "Customer does not meet age requirement"
    )
    assert driver.remaining_seats() == 20

# Makes sure tickets can not go under 0
def test_AT05_zero_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(0)

    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20

# Negative ticket amount is impossible
def test_AT06_negative_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(-1)

    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20

# Disallows bookings if it would put tickets under 0
def test_AT07_insufficient_available_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 5)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(6)

    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Not enough seats available"
    assert driver.remaining_seats() == 5

# Display message for sold out movie displays properly
def test_AT08_sold_out_movie():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 0)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Movie sold out"
    assert driver.remaining_seats() == 0
