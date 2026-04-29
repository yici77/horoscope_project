import os
import star_day
import star_week
import star_month
import star_analysis
import star_statistic
import star_chart


path = os.path.dirname(os.path.abspath(__file__))

os.makedirs(os.path.join(path, "day"), exist_ok=True)
os.makedirs(os.path.join(path, "week"), exist_ok=True)
os.makedirs(os.path.join(path, "month"), exist_ok=True)


# Scrapying
star_day.call_day()
star_week.call_week()
star_month.call_month()

# Analysis
star_analysis.call_analysis()

# Statistic
star_statistic.call_statistic()

# Chart
star_chart.call_plot()
