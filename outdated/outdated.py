def main():
    months = {
    "January" : 1,
    "February" : 2,
    "March" : 3 ,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September" : 9,
    "October" : 10,
    "November": 11,
    "December" : 12
    }
    while True:
        text = input("Date: ").title()
        if "/" in text:
            try:
                month, day, year = text.split("/")
                month = int(month)
                day = int(day)
                year = int(year)
                if 1<=month<=12:
                    if 1<=day<=31:
                        print(f"{year}-{month:02}-{day:02}")
                        break
            except ValueError:
                pass

        elif "," in text:
            try:
                text = text.replace(",", "")
                month, day, year = text.split(" ")
                day = int(day)
                year = int(year)
                if 1 <= day <= 31:
                    if month in months:
                        month_num = months[month]
                        print(f"{year}-{month_num:02}-{day:02}")
                        break
            except ValueError:
                pass

main()
