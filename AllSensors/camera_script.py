from picamera2 import Picamera2, Preview
import datetime
import time
import os
def capture_image(experiment_name, pic_counter, picam2):
    output_dir = f'/home/haniliu/Desktop/Data/{experiment_name}'
    os.makedirs(output_dir, exist_ok=True)
    
    
    still_config = picam2.create_still_configuration({"size" : (1200, 800)})
    picam2.configure(still_config)    
    picam2.start()
    time.sleep(2)  # Warm-up the camera for 2 seconds
    
    # Capture the image
    image_name = os.path.join(output_dir, f'{pic_counter:06d}.jpg')
    picam2.capture_file(image_name)
    
    pic_counter += 1
    
    # Clean up the camera after capturing
    picam2.stop()
    picam2.stop_preview()
    
    # Adding a short delay to allow the camera to fully release
    time.sleep(1)  # Adjust time as necessary to avoid repeated access issues
    
    return pic_counter

