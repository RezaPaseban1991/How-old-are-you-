import datetime
now = datetime.datetime.now()

print(now)  
a = int(input( 'what year was you born?'))
b = int(input( 'what month was you born?'))
c = int(input('what day was you born?'))
d = int(now.year)
e = int(now.month)
f = int(now.day)
year = d - a
if e < b:
 year -= 1
 
month = e - b 
if e <= b:
    month = e
day = f - c
if f <= c:
    day = f
 
print (f'you are {year} year, {month} month and {day} day old ')
