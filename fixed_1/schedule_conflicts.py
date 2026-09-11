from datetime import time

def find_schedule_conflicts(intervals):
    result = []
    i, k = (0, 0)
    for i in range(len(intervals)):
        intervals[i] = (time.strptime(intervals[i][0], "%H:%M"), time.strptime(intervals[i][1], "%H:%M"))
    intervals = sorted(intervals, key=lambda x: x[0].hour)

    i,k = (0,1) 
    while i < len(intervals)-1:
        print(f"i = {i} : {intervals[i]}")
        while k < len(intervals) and intervals[i][1] > intervals[k][0]:
            print(f"k = {k} : {intervals[k]}")
            result.append([(intervals[i][0].strftime("%H:%M"),
                            intervals[i][1].strftime("%H:%M")),
                           (intervals[k][0].strftime("%H:%M"),
                            intervals[k][1].strftime("%H:%M"))])
            k+=1
        i+=1
        k=i+1
    return result
