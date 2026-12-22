import time
import board
import busio
import adafruit_bh1750

# Initialize I2C bus using CircuitPython's `busio`
i2c = busio.I2C(board.SCL, board.SDA)

# Initialize the BH1750 sensor
sensor = adafruit_bh1750.BH1750(i2c)

def read_light():
    try:
        lux = sensor.lux  # Read the light intensity in lux
        return lux
    except Exception as e:
        print(f"Error reading sensor: {e}")
        return None
