import serial 
import numpy as np
import pickle 
from tflite_runtime.interpreter import Interpreter
from sklearn.preprocessing import StandardScaler 

#LOAD TFLITE MODEL 
interpreter = Interpreter(model_path="kitchen_activity_model(1).tflite")
interper.allocate_tensors()

input_details = interpreter.get_input_details()
output_details= interpreter.get_output_details()

with open("label_encoder(1).pkl","rb") as f:
    classes = pickle.load(f)

with open("scaler.pkl","rb") as f:
	scaler=pickle.load(f)
	
ser = serial.Serial('/dev/ttyUSB00',9600)

print("Ready for prediction ")

try:
	while True:
		line = ser.readline().decode('utf-8').strip()
		if line:
			try:
				sensor_values = np.array([float(x) for x in line.split(",")]);
				print(f"Received: {sensor_values}")
				
				scaled_values= scaler.transform(sensor_values.reshape(1,-1)).astype(np.float32)
				
				interpreter.set_tensor(input_details[0]['index'],scaled_values)
				interpreter.invoke()
				prediction= interpreter.get_tensor(output_details[0]['index'])[0]
				prediction_label= classes[np.argmax(prediction)]
				
				print("Prediction: ",predicted_label,"| Confidence:",round(np.max(prediction),2))

			except Exception as e:
				print(f" error processing line : {line} | {e}")
	
except KeyboardInterrupt:
		ser.close()
		print("Stopped by user.")
