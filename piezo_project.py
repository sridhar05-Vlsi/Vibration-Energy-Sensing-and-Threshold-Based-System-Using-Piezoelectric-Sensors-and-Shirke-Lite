import spidev
import time
import gpiod

# ---------------- CONFIG ----------------
SPI_BUS = 0
SPI_DEVICE = 0
LED_GPIO = 17
THRESHOLD = 20
VREF = 3.3

# ---------------- SPI SETUP ----------------
spi = spidev.SpiDev()
spi.open(SPI_BUS, SPI_DEVICE)
spi.max_speed_hz = 1350000

# ---------------- GPIO SETUP ----------------
chip = gpiod.Chip('gpiochip0')
led_line = chip.get_line(LED_GPIO)
led_line.request(consumer="piezo_led", type=gpiod.LINE_REQ_DIR_OUT)

# ---------------- ADC READ FUNCTION ----------------
def read_channel(channel):
    adc = spi.xfer2([1, (8 + channel) << 4, 0])
    return ((adc[1] & 3) << 8) + adc[2]

print("System Started... Tap the Piezo")

try:
    while True:
        value = read_channel(0)
        voltage = (value * VREF) / 1023

        print(f"ADC: {value}  |  Voltage: {voltage:.2f} V")

        if value > THRESHOLD:
            led_line.set_value(1)
        else:
            led_line.set_value(0)

        time.sleep(0.2)

except KeyboardInterrupt:
    print("\nStopping...")
    led_line.set_value(0)
    led_line.release()
    spi.close()
