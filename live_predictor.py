import serial
import time
import joblib
import pandas as pd
from datetime import datetime

model = joblib.load('dist_model.pkl')
le = joblib.load('dist_label_encoder.pkl')

SERIAL_PORT='/dev/ttyUSB0'
BAUD_RATE= 9600

ser=serial.Serial(SERIAL_PORT,BAUD_RATE)
time.sleep(2)

csv_file='live_predictions.csv'
df= pd.DataFrame(columns=['Timestamp','Distance','PredictedLabel'])
df.to_csv(csv_file,index=False)

print("Live prediction started .. press crtl+C to stop. \n")

try:
	while True:
		line = ser.readline().decode(errors='ignore').strip()
		try:
			distance=float(line)
			prediction=model.predict([[distance]])
			predicted_label=le.inverse_transform(prediction)[0]
			timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
			
			print(f"{timestamp}|{distance:.1f} cm -> {predicted_label}")
			
			with open(csv_file,'a') as f:
				f.write(f"{timestamp}, {distance:.2f},{predicted_label}\n")
				
			time.sleep(0.5)
		except ValueError:
			continue
			
except KeyboardInterrupt:
	print("\n Stopped by user.")
	ser.close()
