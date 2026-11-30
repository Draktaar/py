import datetime as datetime
import time as tm

date = datetime.datetime.now()
epoch_time = date.timestamp()

print("Seconds since January 1, 1970:", "{:,.4f}".format(epoch_time), "or", "{:.2e}".format(epoch_time), "in scientific notation")
print(date.strftime("%b %d %Y"))