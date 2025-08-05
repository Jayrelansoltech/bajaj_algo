from ultralytics import YOLO
import numpy as np
import time
import os
import cv2
raweimage="/home/etpl/CHETAK/Algorithm/TEST_DATA/24march/cam7"
infimage="/home/etpl/CHETAK/Algorithm/TEST_DATA/24march_inf_cam7_new"
if not os.path.exists(infimage):
     os.makedirs(infimage)
model1 = YOLO("/home/etpl/CHETAK/Algorithm/Model/Model_4/model4.pt")  # Load the YOLO model using model path 1
class_names_1 = model1.names

for folder in os.listdir(raweimage):
   
        data=cv2.imread(os.path.join(raweimage,folder))
       # crop_image=data[987:1762,1029:1883]
        cropped_image=data[987:1762,1029:1883]
        results = model1.predict(cropped_image,conf=0.5)
        for r in results:
                boxes = r.boxes  # Boxes object for bbox outputs
                masks = r.masks
        if masks is not None:
            masks = masks.data.cpu()
            for seg, box in zip(masks.data.cpu().numpy(), boxes):
                labelname = class_names_1[int(box.cls)]
                xmin = int(box.data[0][0])
                ymin = int(box.data[0][1])
                xmax = int(box.data[0][2])
                ymax = int(box.data[0][3])
                score = round(float(box.conf), 3)
                color = (0, 255, 0)

                cv2.rectangle(cropped_image, (xmin, ymin), (xmax, ymax), (0, 255, 0), 2)
                cv2.putText(cropped_image, f"{labelname}: {score:.2f}", (xmin, ymin - 10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 4)
              #  cv2.putText(data, labelname, (1, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
                # if labelname=="premium_headlamp":
        filname=os.path.join(infimage,f"{folder}_{int(time.time()*1000)}.jpg")
        cv2.imwrite(filname,cropped_image)
                