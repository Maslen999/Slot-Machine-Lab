from gpiozero import LED, Button
from signal import pause
import tm1637, time, random

red = LED(12)
button = Button(18)
display = tm1637.TM1637(clk=21, dio=16)

def gamble():
    a = random.randint(0, 9)
    b = random.randint(0, 9)
    c = random.randint(0, 9)
    d = random.randint(0, 9)

    display.show(f"{a}{b}{c}{d}")

    if a == b == c == d:
        print("JACKPOT!")
        for i in range(6):
            red.on()
            time.sleep(.5)
            red.off()
            time.sleep(.5)

def rigged():
    win_probability = 0.33

    if random.random() < win_probability:
        digit = random.randint(0, 9)
        a = b = c = d = digit
    else:
        a = random.randint(0, 9)
        b = random.randint(0, 9)
        c = random.randint(0, 9)
        d = random.randint(0, 9)

    display.show(f"{a}{b}{c}{d}")

    if a == b == c == d:
        print("JACKPOT!")
        for i in range(6):
            red.on()
            time.sleep(.5)
            red.off()
            time.sleep(.5)

#button.when_pressed = gamble
button.when_pressed = rigged

try:
    print("Press the button to spin")
    pause()

except KeyboardInterrupt:
    print()
    print("Resetting...")
    display.write([0, 0, 0, 0])