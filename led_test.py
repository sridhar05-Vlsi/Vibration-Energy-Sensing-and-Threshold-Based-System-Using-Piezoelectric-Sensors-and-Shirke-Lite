import gpiod
import time

LED_GPIO = 17

chip = gpiod.Chip('gpiochip0')
led = chip.get_line(LED_GPIO)
led.request(consumer="test", type=gpiod.LINE_REQ_DIR_OUT)

while True:
    led.set_value(1)
    time.sleep(1)
    led.set_value(0)
    time.sleep(1)
