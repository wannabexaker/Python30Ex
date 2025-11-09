# --- Python Date Today ---

# Import the date class from the datetime module
from datetime import date

# Create a date object representing today's date
todays_date = date.today()

# Display today's full date
print("Current date:", todays_date)

# Display each part separately
print("Current year:", todays_date.year)
print("Current month:", todays_date.month)
print("Current day:", todays_date.day)

# Display all parts on one line
print("Current year:", todays_date.year, "Current month:", todays_date.month, "Current day:", todays_date.day)
