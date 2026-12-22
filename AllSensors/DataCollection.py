import datetime
import time
import csv
import os
from picamera2 import Picamera2, Preview
from temp_sensor import read_temp
from light_sensor import read_light
from camera_script import capture_image

# Experiment parameters
experiment_name = 'testwires'
experiment_duration = 29  # in hours
seconds_per_data = 60 # in seconds

pic_counter = 0
picam2 = Picamera2()

# Preview
preview_config = picam2.create_preview_configuration()
picam2.configure(preview_config)
picam2.options["quality"] = 95
picam2.start_preview(Preview.QT)
picam2.start()
pause = input('Press Enter to end preview and continue')
picam2.stop_preview()
picam2.stop()


# Open the CSV file for writing
output_dir = f'/home/rijof/Desktop/Data/{experiment_name}'
os.makedirs(output_dir, exist_ok=True)
csv_file = f'/home/rijof/Desktop/Data/{experiment_name}/data_collection.csv'
with open(csv_file, mode='a', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Timestamp', 'Temperature (C)', 'Light Intensity (lux)', 'Image Filename'])

    # Start collecting data
    start_time = datetime.datetime.now()  # Use datetime for better control over time
    last_announced_hour = -1  # full hours of recording elapsed (0, 1, 2, …) like MozzieMonitor

    while True:
        hour_elapsed = (
            datetime.datetime.now() - start_time
        ).total_seconds() / 3600.0
        if hour_elapsed >= experiment_duration:
            break

        h_int = int(hour_elapsed)
        if h_int > last_announced_hour:
            last_announced_hour = h_int
            print(
                "This is a new hour. It has been "
                f"{h_int} / {experiment_duration} hours of recording"
            )

        # Get the current timestamp
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Collect temperature data
        temperature = read_temp()

        # Collect light intensity data
        light_intensity = read_light()

        # Camera (same messages as MozzieMonitor_Control; drop warmup print if capture_image already logs it)
        # print(datetime.datetime.now(), "This is a new minute")
        # print("Taking picture #" + str(pic_counter) + " now")
        # print("Warming up camera for 2 s...")
        pic_counter = capture_image(experiment_name, pic_counter, picam2)

        # Write data to CSV
        writer.writerow([timestamp, temperature, light_intensity, f'{pic_counter-1:06d}.jpg'])

        print(
            f"{timestamp} | Elapsed: {hour_elapsed:.2f} / {experiment_duration} h | "
            f"image {pic_counter-1:06d}.jpg"
        )
        
        if temperature is None:
            print(timestamp, ": Failed to capture temperature!")
        if light_intensity is None:
            print(timestamp, ": Failed to capture light intensity!")

        # Wait for the next minute
        time.sleep(seconds_per_data - 3)  # -3 to adjust for camera script delay

print(f"Data collection completed! All data saved to {csv_file}.")
