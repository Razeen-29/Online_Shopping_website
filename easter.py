#!/usr/bin/python3
import cgi
import cgitb

cgitb.enable()  # Enable detailed error reporting for CGI

# Function to calculate the Easter date
def Easter(year):
    a1 = year % 19
    b1 = year // 100
    c1 = year % 100
    d1 = b1 // 4
    e1 = b1 % 4
    g1 = (8 * b1 + 13) // 25
    h1 = (19 * a1 + b1 - d1 - g1 + 15) % 30
    j1 = c1 // 4
    k1 = c1 % 4
    m1 = (a1 + 11 * h1) // 319
    r1 = (2 * e1 + 2 * j1 - k1 - h1 + m1 + 32) % 7
    month = (h1 - m1 + r1 + 90) // 25
    day = (h1 - m1 + r1 + month + 19) % 32
    return day, month, year

# Function to format the date numerically
def numeric_date(day, month, year):
    return f"{day:02}/{month:02}/{year}"

# Function to format the date in verbal format
def verbal_date(day, month, year):
    months_in_year = {
        1: "January", 2: "February", 3: "March", 4: "April",
        5: "May", 6: "June", 7: "July", 8: "August",
        9: "September", 10: "October", 11: "November", 12: "December"
    }
    suffix = superscrsuff(day)
    return f"{day}<sup>{suffix}</sup> {months_in_year[month]} {year}"

# Function to get suffix for the day 
def superscrsuff(day):
    if day in [1, 21, 31]:
        return "st"
    elif day in [2, 22]:
        return "nd"
    elif day in [3, 23]:
        return "rd"
    else:
        return "th"

# Function to select the output format for user
def output_format(day, month, year, format_choice):
    if format_choice == "numeric":
        return numeric_date(day, month, year)
    elif format_choice == "verbose":
        return verbal_date(day, month, year)
    elif format_choice == "both":
        return f"{numeric_date(day, month, year)} ({verbal_date(day, month, year)})"

# Print headers seperatley for better understanding
print('Content-Type: text/html; charset=utf-8')
print('')

# Handle form data for cgi
form = cgi.FieldStorage()
year = form.getvalue('year', 2024)
output_format_choice = form.getvalue('format', 'numeric')

try:
    year = int(year)
except (ValueError, TypeError):
    year = 2024

try:
    day, month, year = Easter(year)
    result = output_format(day, month, year, output_format_choice)
except Exception as e:
    result = f"Error calculating Easter date: {e}"

# Output HTML response with some design to make it presentable
print('<!DOCTYPE html>')
print('<html>')
print('<head><link rel="stylesheet" type="text/css" href="../output.css"/> <title>Easter Date Calculator </title></head>')
print('<body>')
print('<h1>Easter Date Calculator: </h1>')
print('<h1>  </h1>')
print('<br>')
print(f"<p> Easter date for {year}: {result}</p>")
print('</body>')
print('</html>')
