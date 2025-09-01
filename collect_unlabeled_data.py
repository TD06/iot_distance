import serial 
import csv
import time
from datetime import datetime
import os

SERIAL_PORT='/dev/ttyUSB0'
BAUD_RATE=9600
SAVE_PATH='unlabeled_data.csv'
READ_INTERVAL=1.0

try:
	ser=serial.Serial(SERIAL_PORT,BAUD_RATE,timeout=2)
	time.sleep(2)
	print(f"Connected to {SERIAL_PORT} at {BAUD_RATE} baud.")
except Exception as e:
	print(f"Could  not connect to serial port : {e}")
	exit()
    
header =['Timestamp', 'distance (cm)']
file_exists =os.path.exists(SAVE_PATH)

with open(SAVE_PATH, 'a', newline='')as csvfile:
	writer = csv.writer(csvfile)
	
	if not file_exists:
		writer.writerow(header)
		
	print(f"logging distance data to (SAVE_PATH)...\nPress Ctrl+C to stop.")   
	
	try:
		while True:
			line=ser.readline().decode('utf-8').strip()
			try:
				distance=float(line)
				timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
				writer.writerow([timestamp,distance])
				csvfile.flush()
				print(f"{timestamp}-> {distance:.2f}cm")
				time.sleep(READ_INTERVAL)
			except ValueError:
				continue
				
	except KeyboardInterrupt:
		print("\n stopped by user.")
		ser.close()
