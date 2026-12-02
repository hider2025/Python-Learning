def main():
    items = {}
    while True:
        try:
            item = input()
            if item in items:
                items[item] += 1
            else:
                items[item] = 1
        except EOFError:
            break

    # چاپ نتایج فقط یک بار و پس از پایان حلقه while
    for item in sorted(items):
        print(f"{items[item]} {item.upper()}")

if __name__ == "__main__":
    main()
