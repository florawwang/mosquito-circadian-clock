import os
import glob
import time

# Load the 1-wire module
os.system('modprobe w1-gpio')
os.system('modprobe w1-therm')

# Find the sensor directory (assuming only one DS18B20 is connected)
sensor_dir = glob.glob('/sys/bus/w1/devices/28*')
if not sensor_dir:
    raise Exception("No DS18B20 sensor found!")        # Double check if the sensor exists
sensor_path = os.path.join(sensor_dir[0], 'w1_slave')  # Construct the correct path to the sensor's w1_slave file

def read_temp_raw():
    try:
        with open(sensor_path, 'r') as f:
            return f.readlines()
    except Exception as e:
        print(f"[ERROR] Failed to open sensor file: {e}")
        return []


def read_temp():
    max_retries = 10
    for i in range(max_retries):
        lines = read_temp_raw()
        if len(lines) < 2 or lines[0].strip()[-3:] != 'YES':
            time.sleep(0.2)
            continue
        temp_data = lines[1].split('t=')[1]  # Extract the temperature data (after 't=')
        temp_c = float(temp_data) / 1000.0  # Convert the temperature to Celsius (dividing by 1000)
        return temp_c
    return None
