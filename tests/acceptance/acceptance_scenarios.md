
# Feature: Movie Ticket Booking

## AT01 - Successful booking

Given a movie has 20 available seats
And a customer is 25 years old
When the customer books 2 tickets
Then the booking succeeds
And 18 seats remain available

## AT02 - Minimum customer age

Given a movie has 20 available seats
And a customer is 13 years old
When the customer books 1 ticket
Then the booking succeeds
And 19 seats remain available

## AT03 - Booking all available seats

Given a movie has 5 available seats
And a customer is 25 years old
When the customer books 5 tickets
Then the booking succeeds
And 0 seats remain available

## AT04 - Underage customer

Given a movie has 20 available seats
And a customer is 12 years old
When the customer books 2 tickets
Then the booking fails
And 20 seats remain available

## AT05 - Zero ticket quantity

Given a movie has 20 available seats
And a customer is 25 years old
When the customer books 0 tickets
Then the booking fails
And 20 seats remain available

## AT06 - Negative ticket quantity

Given a movie has 20 available seats
And a customer is 25 years old
When the customer books -1 tickets
Then the booking fails
And 20 seats remain available

## AT07 - Insufficient available seats

Given a movie has 5 available seats
And a customer is 25 years old
When the customer books 6 tickets
Then the booking fails
And 5 seats remain available

## AT08 - Sold-out movie

Given a movie has 0 available seats
And a customer is 25 years old
When the customer books 1 ticket
Then the booking fails
And 0 seats remain available
