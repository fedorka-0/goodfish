import calendar
import datetime

MONTH_NAMES = [
    '', 'Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь',
    'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь',
]


def build_month_calendar(year, month, booked_dates):
    """Строит сетку дней месяца для отображения календаря бронирований.

    booked_dates ожидается как множество datetime.date, которые считаются занятыми.
    Возвращает словарь с неделями (списками дней) и названием месяца.
    """
    cal = calendar.Calendar(firstweekday=0)
    weeks = []
    for week in cal.monthdayscalendar(year, month):
        week_days = []
        for day in week:
            if day == 0:
                week_days.append(None)
            else:
                current_date = datetime.date(year, month, day)
                week_days.append({
                    'day': day,
                    'date': current_date,
                    'is_booked': current_date in booked_dates,
                    'is_past': current_date < datetime.date.today(),
                })
        weeks.append(week_days)
    return {
        'weeks': weeks,
        'month_name': MONTH_NAMES[month],
        'year': year,
        'month': month,
    }


def get_next_month(year, month):
    if month == 12:
        return year + 1, 1
    return year, month + 1


def get_prev_month(year, month):
    if month == 1:
        return year - 1, 12
    return year, month - 1
