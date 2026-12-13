from pyfiglet import Figlet, FigletFont
import sys
import random

if len(sys.argv) == 1:
    fonts = FigletFont.getFonts()
    font = random.choice(fonts)

    figlet = Figlet(font=font)

elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"]:
    fonts = FigletFont.getFonts()

    if sys.argv[2] not in fonts:
        sys.exit("Invalid usage")

    figlet = Figlet(font=sys.argv[2])

else:
    sys.exit("Invalid usage")

text = input("Input: ")
print(figlet.renderText(text))
