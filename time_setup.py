import time
import math


def countdown(ammount_of_time):

    total_time = ammount_of_time
    seen_minute = 0

    for seconds in range(1, total_time):
        seconds_remaning = total_time - seconds
        curr_minute = f"{math.floor(seconds_remaning / 60):.0f}"

        if seconds_remaning > 60:
            if seen_minute != curr_minute:
                print(f"Minutes remaining: {curr_minute}")
                seen_minute = curr_minute
        else:
            print(f"Seconds remaining: {seconds_remaning}")
                
        time.sleep(1)
        