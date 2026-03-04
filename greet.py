import time
t = time.localtime()
h , m , s = t.tm_hour , t.tm_min , t.tm_sec

if (h>=3 and h < 12):
    print("Good Morning, Sir")
elif(h>=12 and h < 17):
    print("Good Afternoon, Sir")
elif(h>=17 and h < 21):
    print("Good Evening, Sir")
else:
    print("Good Night, Sir")
print(f"Current Time: {h:02}:{m:02}:{s:02}")
    