def main():
    while True:
        try:
            a, b = input("Fraction: ").split("/")
            a = int(a)
            b = int(b)
            if a < 0 or a > b:
                raise ValueError
            Fuel_Gauge = round(a / b * 100)
            if Fuel_Gauge >= 99:
                print("F")
            elif Fuel_Gauge <= 1:
                print("E")
            else:
                Fuel_Gauge = str(Fuel_Gauge)
                print(Fuel_Gauge + "%")
            break
        except ValueError:
            print("مقدار صحیح نیست")
        except ZeroDivisionError:
            print("تقسیم بر صفر ممکن نیست")
main()
