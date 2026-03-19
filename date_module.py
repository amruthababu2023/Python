import datetime

time = datetime.datetime.now()
print(time)

time2 = datetime.datetime(2022,3,10)
print(time2)

print(time.year)
print(time.strftime("%D"))