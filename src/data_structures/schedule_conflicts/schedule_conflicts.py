from datetime import datetime

def find_schedule_conflicts(intervals):
    """
    Находит все конфликтующие пары интервалов времени, включая интервалы через полночь.
    
    Аргументы:
        intervals: список кортежей вида [("HH:MM", "HH:MM"), ...]
        
    Возвращает:
        Список кортежей конфликтующих пар интервалов [(interval1, interval2), ...]
    """
    result = []
    for i in range(len(intervals)-1):
        first = datetime.strptime(intervals[i][1], "%H:%M")
        second = datetime.strptime(intervals[i+1][0], "%H:%M")
        if first > second:
            result.append((intervals[i],intervals[i+1]))
        first = second
    return result