import time

minutes, seconds = int(input("Enter minutes: ")), int(input("Enter seconds: "))
total_seconds = minutes * 60 + seconds
while total_seconds > 0:
    mins, secs = divmod(total_seconds, 60)
    timer = f"{mins:02d}:{secs:02d}"
    print(timer, end="\r")
    time.sleep(1)
    total_seconds -= 1