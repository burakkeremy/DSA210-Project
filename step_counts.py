import sys
import csv
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime, timedelta

# Use only iPhone records to avoid iPhone/Watch double counting.

totals = defaultdict(float)
seen = set()

for _, element in ET.iterparse(sys.argv[1], events=('end',)):
    if element.tag == 'Record':
        a = element.attrib

        if (
            a.get('type') == 'HKQuantityTypeIdentifierStepCount'
            and 'iphone' in a.get('sourceName', '').lower()
        ):
            key = (a['startDate'], a['endDate'], a['value'])

            if key not in seen:
                seen.add(key)

                start = datetime.fromisoformat(a['startDate'])
                end = datetime.fromisoformat(a['endDate'])

                duration = (end - start).total_seconds()
                steps = float(a['value'])

                if duration <= 0:
                    totals[start.date()] += steps
                else:
                    cursor = start

                    while cursor < end:
                        midnight = (
                            cursor + timedelta(days=1)
                        ).replace(
                            hour=0, minute=0,
                            second=0, microsecond=0
                        )

                        stop = min(midnight, end)

                        totals[cursor.date()] += (
                            steps
                            * (stop - cursor).total_seconds()
                            / duration
                        )

                        cursor = stop

    element.clear()

with open('daily_steps.csv', 'w', newline='') as f:
    w = csv.writer(f)

    w.writerow([
        'date', 'steps', 'year',
        'month', 'weekday', 'period'
    ])

    for day, steps in sorted(totals.items()):

        # Exclude the incomplete final day.
        if day == max(totals):
            continue

        if day.month in (1, 4, 6, 11):
            period = 'Exam month'
        elif day.month in (7, 8):
            period = 'Summer'
        else:
            period = 'Other month'

        w.writerow([
            day.isoformat(),
            round(steps),
            day.year,
            day.month,
            day.strftime('%A'),
            period
        ])

print('Days exported:', len(totals) - 1)