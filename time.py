from datetime import datetime, timedelta
import time

# curr_time = datetime.now() - timedelta(days = 2)
# yesterday_beginning = datetime(curr_time.year, curr_time.month, curr_time.day,0,0,0,0)
# since_unix = int(time.mktime(yesterday_beginning.timetuple()))*1000
# since_uni = int(time.mktime(time.localtime(since_unix)))
# dwh_date = yesterday_beginning.strftime('%Y-%m-%d')

# print(int(time.mktime(time.localtime(since_unix))))
# print(int(time.mktime(yesterday_beginning.timetuple()))*1000)
# print(datetime(curr_time.year, curr_time.month, curr_time.day,0,0,0,0))
# print(curr_time)

# choose two dates
start_date = datetime.now() - timedelta(days = 2)
end_date = datetime.now() 
print('start date ' + str(start_date))
print('end date ' + str(end_date))

# removed (.) partfrom it and 
start_date2 = datetime(start_date.year, start_date.month, start_date.day,0,0,0)
end_date2 = datetime(end_date.year, end_date.month, end_date.day,23,59,59)
print('\nstart date2 ' + str(start_date2))
print('end date2 ' + str(end_date2))

# convert it into miliseconds
start_mili = int(time.mktime(start_date2.timetuple()))*1000
end_mili = int(time.mktime(end_date2.timetuple()))*1000
print('\nstart date2 ' + str(start_mili))
print('end date2 ' + str(end_mili))
# print(start_date2.timetuple())

# print the list of date
while start_date2 <= end_date2:
    print(start_date2.strftime('%Y-%m-%d'))
    start_date2 += timedelta(days=1) 