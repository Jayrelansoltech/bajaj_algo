from ultralytics import YOLO
import numpy as np
import random
import time
import datetime
import cv2
import xml.etree.ElementTree as ET
import os
import pymysql
import easyocr
import KIOSK 
import Exetned_socket
import sys
from collections import Counter
import logging
import subprocess
import traceback

import json

script_path="/home/etpl/CHETAK/SERVICE/touchscreen.sh"
# from video_capture import VideoCapture
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("/home/etpl/CHETAK/LOGS/ALGORITHM_V4.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

class Parameter_DATABASE_CONNECTION:
    def __init__(self):
        try:
            # Load and parse the XML config file
            XML_CONFIG = "Config.xml"
            config_parse = ET.parse(XML_CONFIG)
            config_root = config_parse.getroot()

            # Access model paths and image paths from the XML config
            self.modelpath_1 = config_root.find("ModelPath_1_2_7").text
            self.modelpath_2 = config_root.find("ModelPath_3_6").text
            self.modelpath_3 = config_root.find("ModelPath_4_5_8").text
            self.modelpath_CROP = config_root.find("ModelPath_CROP").text
            self.Model5=config_root.find("Model_5").text
            self.Model6=config_root.find("Model_6").text
            
            self.Raw_Images_path = config_root.find("Raw_Images").text
            self.Inferences_images_path = config_root.find("Inference_images").text
            self.RAW_Backup_images_path=config_root.find("RAW_BACKUP_IMAGES").text
            self.NOTOKIMAGE=config_root.find("NOTOK_IMAGES").text

            #DATABASE CRED
            self.HOST = config_root.find("HOST").text
            self.DATABASE_NAME = config_root.find("DATABASE_NAME").text
            self.TABEL_NAME = config_root.find("TABEL_NAME").text
            self.USER_NAME = config_root.find("USER_NAME").text
            self.PASSWORD = config_root.find("PASSWORD").text
            self.ALARM_STATUS="/home/etpl/CHETAK/Algorithm/ALARAM_STATUS/"
            
        except Exception as e:
            print(f"Error loading XML configuration: {e}")
    
    def getconnection(self):
        try:
            self.databaseconnection=pymysql.connect(host=self.HOST,
                             user=self.USER_NAME,
                             password=self.PASSWORD,
                             database=self.DATABASE_NAME,
                             )
        except Exception as e:
            print(e) 
            self.databaseconnection=None
        return self.databaseconnection

    def fetch_Bypass_Part(self,varient,color):
        try:
          #  color=color.capitalize()
            if varient==None:
                varient="pro"
            if color==None:
                color="black"
            if color=="hazelwood":
                color="hazelnut"

            varient_Tabel=f"{varient}_variant"
            Bypass_Part_Dict={"Instrument_Cluster":"","Control_Switch":"","Front_Indicator_LH":"","Rear_Indicator_LH":"","Rear_Indicator_RH":"","Rear_Panel":"","Driver_motor":"","Glove_Box_RH":"","Neck_Piece":"","Front_Indicator_RH":"","Head_Lamp":"","Grab_Handle":"",}
            self.connection=self.getconnection()
            cursor=self.connection.cursor()
          #  query=f"select part,isbypass from {varient_Tabel} where color ={color};"
            query=f"SELECT part,isbypass FROM chetak_db.{varient_Tabel} where color='{color}';"
            cursor.execute(query)
            data=cursor.fetchall()
            if data:
                Instrument_Cluster=data[4][1]
                Control_Switch_RH=data[5][1]
                Control_Switch_LH=data[6][1]
                Front_Indicator_LH=data[7][1]
                Rear_Indicator_LH=data[0][1]
                Rear_Indicator_RH=data[2][1]
                Rear_Panel=data[1][1]
                # Glove_Box_LH=data[8][1]
                Driver_motor=data[9][1]
                Glove_Box_RH=data[10][1]
                Neck_Piece=data[12][1]
                Front_Indicator_RH=data[11][1]
                Head_Lamp=data[15][1]
                Grab_Handle=data[14][1]
                FRONTDECAL=data[13][1]
                REARDECAL=data[3][1]
                SIDE_RAIL_LH=data[16][1]
                SIDE_RAIL_RH=data[17][1]
            
            Bypass_Part_Dict.update({"Instrument_Cluster":Instrument_Cluster,"Control_Switch_RH":Control_Switch_RH,"Control_Switch_LH":Control_Switch_LH,"Front_Indicator_LH":Front_Indicator_LH,"Rear_Indicator_LH":Rear_Indicator_LH,"Rear_Indicator_RH":Rear_Indicator_RH,"Rear_Panel":Rear_Panel,"Driver_motor":Driver_motor,"Glove_Box_RH":Glove_Box_RH,"Neck_Piece":Neck_Piece,"Front_Indicator_RH":Front_Indicator_RH,"Head_Lamp":Head_Lamp,"Grab_Handle":Grab_Handle,"Front_Decal":FRONTDECAL,"Rear_Decal":REARDECAL,"SIDE_RAIL_LH":SIDE_RAIL_LH,"SIDE_RAIL_RH":SIDE_RAIL_RH})

        except Exception as e:
            print(e)
            data=None
        return Bypass_Part_Dict

    def Insert_OCR_Table(self,kitnumber):
        try:
            kitnumber=str(kitnumber)
            self.connection=self.getconnection()
            if self.connection!=None:
                cursor=self.connection.cursor()
                query = """
                    INSERT INTO `chetak_db`.`ocr_results` (`kit_number`) VALUES (%s);
                    """
                cursor.execute(query, kitnumber)
                self.connection.commit()
                print("Record inserted successfully.")
        except Exception as e:
            print(e)
    
    
    def Insert_CONNECTION_RAW_DATA(self,kitnumber,varient,color_varient,Instrument_Cluster,Control_Switch,Grab_Handle,Front_Indicator_LH,Front_Indicator_RH,Rear_Indicator_LH,Rear_Indicator_RH,Rear_Panel,Head_Lamp,Neck_Piece,Driver_motor,Glove_Box_RH,kitnumberfolder,Control_Switch_RH_Status,Control_Switch_LH_Status,frontdecalstatus,reardecalstatus,SIDE_RAIL_RH,SIDE_RAIL_LH):
        try:
            Final_Status=""
            self.connection=self.getconnection()
                
            if varient==None:
                varient="pro"
            if color_varient==None:
                color_varient="black"
            varient=f"{varient}_variant"
            
            data=(
                kitnumber,
                varient,
                color_varient,
                Instrument_Cluster,
                Control_Switch_LH_Status,
                Control_Switch_RH_Status,
                Grab_Handle,
                Front_Indicator_LH,
                Front_Indicator_RH,
                Rear_Indicator_LH,
                Rear_Indicator_RH,
                Head_Lamp,
                Neck_Piece,
                Rear_Panel,
                Driver_motor,
                Glove_Box_RH,
                frontdecalstatus,
                reardecalstatus,
                kitnumberfolder,
                SIDE_RAIL_RH,
                SIDE_RAIL_LH
               
            )
            if self.connection!=None:
                cursor=self.connection.cursor()
                query = f"""
            INSERT INTO `chetak_db`.`vision_results_RAW_DATA` ( `kit_number`, `variant_type`, `color`, `Instrument_Cluster`, `Control_Switch_LH`, `Control_Switch_RH`, `Grab_Handle`, `Front_Indicator_LH`, `Front_Indicator_RH`, `Rear_Indicator_LH`, `Rear_Indicator_RH`, `Head_Lamp`, `Neck_Piece`, `Rear_Panel`, `Drive_Motor_Cover`, `Glove_Box`, `Front_Decal`, `Rear_Decal`, `Side_Rail_LH`, `Side_Rail_RH`, `Final_Path`) VALUES ('{kitnumber}', '{varient}', '{color_varient}', '{Instrument_Cluster}', '{Control_Switch_LH_Status}', '{Control_Switch_RH_Status}', '{Grab_Handle}', '{Front_Indicator_LH}', '{Front_Indicator_RH}', '{Rear_Indicator_LH}', '{Rear_Indicator_RH}', '{Head_Lamp}', '{Neck_Piece}', '{Rear_Panel}', '{Driver_motor}', '{Glove_Box_RH}', '{frontdecalstatus}', '{reardecalstatus}', '{SIDE_RAIL_LH}', '{SIDE_RAIL_RH}', '{kitnumberfolder}');
        """
                cursor.execute(query)
                self.connection.commit()
                print("Record Insert_CONNECTION_RAW_DATA successfully.")
        except Exception as e:
            print(e)
        finally:
            cursor.close()
            self.connection.close()
        return Final_Status

    def logs_entry(self,error_message,severity,source_table_name,team):
        try:
            self.connection=self.getconnection()
            if self.connection!=None:
                cursor=self.connection.cursor()
                query = f"""
            INSERT INTO `chetak_db`.`error_logs` ( `error_message`, `severity`, `source_table_name`, `team`) VALUES ('{error_message}','{severity}','{source_table_name}','{team}');
        """
                cursor.execute(query)
                self.connection.commit()
                print("Record inserted successfully.")
        except Exception as e:
            print(e)
    
    def Insert_CONNECTION(self,kitnumber,varient,color_varient,CAM1_STATUS,CAM2_STATUS,CAM3_STATUS,CAM4_STATUS,CAM5_STATUS,CAM6_STATUS,CAM7_STATUS,CAM8_STATUS,Instrument_Cluster,Control_Switch,Grab_Handle,Front_Indicator_LH,Front_Indicator_RH,Rear_Indicator_LH,Rear_Indicator_RH,Rear_Panel,Head_Lamp,Neck_Piece,Driver_motor,Glove_Box_RH,kitnumberfolder,Control_Switch_RH_Status,Control_Switch_LH_Status,frontdecalstatus,reardecalstatus,SIDE_RAIL_RH,SIDE_RAIL_LH):
        try:
            Final_Status=""
            self.connection=self.getconnection()
            if all(cam == "OK" or cam=="BYPASS" for cam in [CAM1_STATUS, CAM2_STATUS, CAM3_STATUS, CAM4_STATUS, CAM5_STATUS, CAM6_STATUS, CAM7_STATUS, CAM8_STATUS]):
                Final_Status="OK"
            else:
                # if all(cam == "NOTOK"  for cam in [CAM1_STATUS, CAM2_STATUS, CAM3_STATUS, CAM4_STATUS, CAM5_STATUS, CAM6_STATUS, CAM7_STATUS, CAM8_STATUS]):
                #     Final_Status="NOTOK"
                # if all(cam == "MISSING"  for cam in [CAM1_STATUS, CAM2_STATUS, CAM3_STATUS, CAM4_STATUS, CAM5_STATUS, CAM6_STATUS, CAM7_STATUS, CAM8_STATUS]):
                #     Final_Status="MISSING"
                if CAM1_STATUS=="MISSING" or CAM2_STATUS=="MISSING" or CAM3_STATUS=="MISSING" or CAM4_STATUS=="MISSING" or CAM5_STATUS=="MISSING" or CAM6_STATUS=="MISSING" or CAM7_STATUS=="MISSING": 
                    Final_Status="MISSING"
                if CAM1_STATUS=="NOTOK" or CAM2_STATUS=="NOTOK" or CAM3_STATUS=="NOTOK" or CAM4_STATUS=="NOTOK" or CAM5_STATUS=="NOTOK" or CAM6_STATUS=="NOTOK" or CAM7_STATUS=="NOTOK": 
                    Final_Status="NOTOK"
            if varient==None:
                varient="pro"
            if color_varient==None:
                color_varient="black"
            varient=f"{varient}_variant"
            
            data=(
                kitnumber,
                varient,
                color_varient,
                CAM1_STATUS,
                CAM2_STATUS,
                CAM3_STATUS,
                CAM4_STATUS,
                CAM5_STATUS,
                CAM6_STATUS,
                CAM7_STATUS,
                CAM8_STATUS,
                Instrument_Cluster,
                Control_Switch_LH_Status,
                Control_Switch_RH_Status,
                Grab_Handle,
                Front_Indicator_LH,
                Front_Indicator_RH,
                Rear_Indicator_LH,
                Rear_Indicator_RH,
                Head_Lamp,
                Neck_Piece,
                Rear_Panel,
                Driver_motor,
                Glove_Box_RH,
                frontdecalstatus,
                reardecalstatus,
                Final_Status,
                kitnumberfolder,
                SIDE_RAIL_RH,
                SIDE_RAIL_LH
               
            )
            if self.connection!=None:
                cursor=self.connection.cursor()
                query = f"""
            INSERT INTO `chetak_db`.`vision_results` ( `kit_number`, `variant_type`, `color`, `camera_1`, `camera_2`, `camera_3`, `camera_4`, `camera_5`, `camera_6`, `camera_7`, `camera_8`, `Instrument_Cluster`, `Control_Switch_LH`, `Control_Switch_RH`, `Grab_Handle`, `Front_Indicator_LH`, `Front_Indicator_RH`, `Rear_Indicator_LH`, `Rear_Indicator_RH`, `Head_Lamp`, `Neck_Piece`, `Rear_Panel`, `Drive_Motor_Cover`, `Glove_Box`, `Front_Decal`, `Rear_Decal`, `Side_Rail_LH`, `Side_Rail_RH`, `Final_Status`, `Final_Path`) VALUES ('{kitnumber}', '{varient}', '{color_varient}', '{CAM1_STATUS}', '{CAM2_STATUS}', '{CAM3_STATUS}', '{CAM4_STATUS}', '{CAM5_STATUS}', '{CAM6_STATUS}', '{CAM7_STATUS}', '{CAM8_STATUS}', '{Instrument_Cluster}', '{Control_Switch_LH_Status}', '{Control_Switch_RH_Status}', '{Grab_Handle}', '{Front_Indicator_LH}', '{Front_Indicator_RH}', '{Rear_Indicator_LH}', '{Rear_Indicator_RH}', '{Head_Lamp}', '{Neck_Piece}', '{Rear_Panel}', '{Driver_motor}', '{Glove_Box_RH}', '{frontdecalstatus}', '{reardecalstatus}', '{SIDE_RAIL_LH}', '{SIDE_RAIL_RH}', '{Final_Status}', '{kitnumberfolder}');
        """
                cursor.execute(query)
                self.connection.commit()
                print("Record inserted successfully.")
        except Exception as e:
            print(e)
            self.logs_entry("ERROR","Critical","ALGORITHM","VISION: Insert_Data_into_Vision_result")
        finally:
            cursor.close()
            self.connection.close()
        return Final_Status

def color_verfication(detectedcolor,actualcolor):
    try:
        colorverify=False
        if detectedcolor==actualcolor:
            colorverify=True
        else:
            colorverify=False
    except Exception as e:
        print(e)
    return colorverify

def inference(parameterobj, model,class_names,images,color_Code,variant,model_5=None,class_names_crop=None):
    try:
        color_varient=color_Code
        varient=variant
        Instrument_Cluster_Status=""
        Control_Switch_Status=""
        Front_Indicator_LH_Status=""
        Rear_Indicator_LH_Status=""
        Rear_Indicator_RH_Status=""
        Rear_Panel_Status=""
        # Glove_Box_LH_Status=""
        Driver_motor_Status=""
        Glove_Box_RH_Status=""
        Neck_Piece_Status=""
        Front_Indicator_RH_Status=""
        Head_Lamp_Status=""
        Grab_Handle_Status=""
        Control_Switch_RH_Status=""
        Control_Switch_LH_Status=""
        detectcolor=""
        detectcolor_front_color=""
        frontdecal_Status=""
        reardecal_Status=""
        SIDE_RAIL_LH_Status=""
        SIDE_RAIL_RH_Status=""
        Rear_Indicator_LH_Variant=""
        Rear_Indicator_RH_Variant=""
        Rear_Panel_Variant=""
        Rear_Decal_Variant=""
        Side_Rail_LH_Color=""
        Side_Rail_RH_Color=""
        headlampcolorfalg=False
        missing_rear_panel_Falg=False
        missing_rear_indicator_lh_Falg=False
        missing_rear_indicator_rh_Flag=False

        Rear_Indicator_LH_Status_Coordainate_List=[]
        Rear_Indicator_RH_Status_Coordainate_List=[]
        Rear_Panel_Status_Coordainate_List=[]
        Instrument_Cluster_Status_Coordinate_List=[]
        Control_Switch_RH_Status_Coordainate_List=[]
        Control_Switch_LH_Status_Coordainate_List=[]
        Front_Indicator_LH_Status_Coodainate_List=[]
        # Glove_Box_LH_Coordinate_List=[]
        Glove_Box_RH_Coordinate_List=[]
        Driver_motor_Status_Coordinate_List=[]
        Neck_Piece_Status_Coordinate_List=[]
        Front_Indicator_RH_Status_Coordiante_List=[]
        frontdecal_Status_Coordinate_List=[]
        reardecal_Status_Coordinate_List=[]
        
        Grab_Handle_Status_Coordinate_List=[]
        Hand_Lamp_Statsu_Coordiante_List=[]
        SIDE_RAIL_LH_Status_LIST=[]
        SIDE_RAIL_RH_Status_LIST=[]
        Camera6_Roi_Coordinate_List = []
        Camera6_Roi_Color_List = []
        image=cv2.imread(os.path.join(parameterobj.Raw_Images_path,images))
        height, width = image.shape[:2]
        resizedimage=cv2.resize(image,(640,640))
        color = (0, 255, 0)
        
        if images=="CAM7.jpg":
            x = 1400
            y = 940
            w = 620
            h = 780
            end_x = min(x + w, width)
            end_y = min(y + h, height)
            start_x = max(x, 0)
            start_y = max(y, 0)
            crop_image=image[start_y:end_y, start_x:end_x]
            results = model.predict(crop_image,conf=0.5)
        elif images=="CAM4.jpg":
            x = 480
            y = 1440
            w = 550
            h = 720
            end_x = min(x + w, width)
            end_y = min(y + h, height)
            start_x = max(x, 0)
            start_y = max(y, 0)
            image = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
            crop_image=image[start_y:end_y, start_x:end_x]
            results = model.predict(crop_image,conf=0.5)
        else:
            results = model.predict(image,conf=0.5)
        #results = model.predict(image, verbose=False,conf=0.5)
        for r in results:
            boxes = r.boxes  # Boxes object for bbox outputs
            masks = r.masks  # Masks object for segment masks outputs

        if masks is not None:
            masks = masks.data.cpu()
            for seg, box in zip(masks.data.cpu().numpy(), boxes):
                labelname = class_names[int(box.cls)]
                xmin = int(box.data[0][0])
                ymin = int(box.data[0][1])
                xmax = int(box.data[0][2])
                ymax = int(box.data[0][3])
                score = round(float(box.conf), 3)
                color = (0, 255, 0)
                if images=="CAM1.jpg":
                    if "roi" in labelname:
                        image_color=labelname.split("_")
                        detectcolor=image_color[-1]
                    if  ("rear_indicator_rh" in labelname or "rear_indicator_lh" in labelname and Rear_Indicator_LH_Status==""):
                        Rear_Indicator_LH_Status_Coordainate_List.append([xmin, ymin, xmax, ymax])
                        Rear_Indicator_LH_Status="OK"
                        split_varinat=labelname.split("_")
                        Rear_Indicator_LH_Variant=split_varinat[0]
                                                

                    if "rear_panel" in labelname :
                        Rear_Panel_Status_Coordainate_List.append([xmin,ymin,xmax,ymax])
                        Rear_Panel_Status="OK"
                        split_varinat=labelname.split("_")
                        Rear_Panel_Variant=split_varinat[0]
                        
                    if "rear_decal" in labelname:
                        reardecal_Status_Coordinate_List.append([xmin,ymin,xmax,ymax])
                        reardecal_Status="OK"
                        split_varinat=labelname.split("_")
                        Rear_Decal_Variant=split_varinat[0]

                    if "missing_rear_panel" in labelname:
                        missing_rear_panel_Falg=True

                    if "missing_rear_indicator_lh" in labelname:
                        missing_rear_indicator_lh_Falg=True
                        

                if images=="CAM2.jpg":
                    if "roi" in labelname:
                        image_color=labelname.split("_")
                        detectcolor=image_color[-1]
                    if  ("rear_indicator_rh" in labelname or "rear_indicator_lh" in labelname and Rear_Indicator_RH_Status != "OK"):
                        Rear_Indicator_RH_Status_Coordainate_List.append([xmin,ymin,xmax,ymax])
                        Rear_Indicator_RH_Status="OK"
                        split_varinat=labelname.split("_")
                        Rear_Indicator_RH_Variant=split_varinat[0]

                    if "rear_panel" in labelname :
                        Rear_Panel_Status_Coordainate_List.append([xmin,ymin,xmax,ymax])
                        Rear_Panel_Status="OK"
                        split_varinat=labelname.split("_")
                        Rear_Panel_Variant=split_varinat[0]
                        
                    if "rear_decal" in labelname:
                        reardecal_Status_Coordinate_List.append([xmin,ymin,xmax,ymax])
                        reardecal_Status="OK"
                        split_varinat=labelname.split("_")
                        Rear_Decal_Variant=split_varinat[0]
                    
                    if "missing_rear_panel" in labelname:
                        missing_rear_panel_Falg=True

                    if "missing_rear_indicator_rh" in labelname:
                        missing_rear_indicator_rh_Flag=True
                    
                        
                if images=="CAM3.jpg":
                    
                    if "side_rail_lh" in labelname or "side_rail_rh" in labelname:
                        SIDE_RAIL_LH_Status_LIST.append([xmin,ymin,xmax,ymax])
                        SIDE_RAIL_LH_Status="OK"
                        cv2.rectangle(image, (xmin, ymin), (xmax, ymax),color , 2)
                        cv2.putText(image, f"OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        image_color=labelname.split("_")
                        Side_Rail_LH_Color=image_color[-1]

                    if "roi_front_indicator" in labelname:
                        image_color_front_indicator=labelname.split("_")
                        detectcolor_front_color=image_color_front_indicator[-1]

                        #crop_Front_indcaitor_data=image[ymin:ymin, xmin:xmin]
                        cropped_image = image[ymin:ymax, xmin:xmax]
                        cv2.imwrite("cropcam3.jpg",cropped_image)


                        results = model_5.predict(cropped_image,conf=0.5)
                        Front_Indicator_LH_Status_Coodainate_List.append([xmin,ymin,xmax,ymax])
                        for r in results:
                            boxes = r.boxes  # Boxes object for bbox outputs
                            masks = r.masks  # Masks object for segment masks outputs

                        if masks is not None:
                            masks = masks.data.cpu()
                            
                            for seg, box in zip(masks.data.cpu().numpy(), boxes):
                                labelname = class_names_crop[int(box.cls)]
                                if "front_indicator_lh" in labelname or "front_indicator_rh" in labelname:
                                    if variant in labelname:
                                        Front_Indicator_LH_Status="OK"
                                    elif variant == "urban" and "green" == detectcolor_front_color and labelname == 'premium_front_indicator_lh':
                                        Front_Indicator_LH_Status = "OK"
                                    else:
                                        Front_Indicator_LH_Status="NOTOK"

                    if "grab_handle" in labelname:
                        Grab_Handle_Status_Coordinate_List.append([xmin,ymin,xmax,ymax])
                        Grab_Handle_Status="OK"
                          
                    # if Control_Switch_LH_Status=="OK" and Control_Switch_RH_Status=="OK":
                    #     Control_Switch_Status="OK"
                        #Instrument_Cluster_Status="OK"


                if images=="CAM4.jpg":
                    headlamp_ymin,headlamp_ymax,headlamp_xmin,headlamp_xmax=1400,1900,600,1200
                    motor_ymin,motor_ymax,motor_xmin,motor_xmax=1800,2300,600,1200
                    if "roi" in labelname:
                        image_color=labelname.split("_")
                        detectcolor=image_color[-1]
                        headlampcolorfalg=True
                   
                    if "headlamp" in labelname:
                        Hand_Lamp_Statsu_Coordiante_List.append([headlamp_xmin,headlamp_ymin,headlamp_xmax,headlamp_ymax])
                        if varient in labelname:
                            Head_Lamp_Status="OK"
                            if headlampcolorfalg==True:
                                break
                        else:
                            color=(0,255,255)
                            Head_Lamp_Status="NOTOK"
                            if headlampcolorfalg==True:
                                break
                    if headlampcolorfalg==True and Head_Lamp_Status!="":
                        break
                    
                    if "driver_motor" in labelname :
                        Driver_motor_Status_Coordinate_List.append([motor_xmin,motor_ymin,motor_xmax,motor_ymax])
                        Driver_motor_Status="OK"
                      
                if images=="CAM5.jpg":
                    
                    image_color=labelname.split("_")
                    if len(image_color) > 0:
                        detectcolor=image_color[-1]
                        if "blue" in detectcolor:
                            detectcolor = "blue"
                        Glove_Box_RH_Coordinate_List.append([xmin,ymin,xmax,ymax])
                            
                        if  varient in labelname:
                            Glove_Box_RH_Status="OK"
                        else:
                            color=(0,0,255)
                            Glove_Box_RH_Status="NOTOK"
                        
                        if Glove_Box_RH_Status == "OK":
                            break
                            

                if images=="CAM6.jpg":
                    if "roi" in labelname and "roi_front_indicator" not  in labelname:
                        image_color=labelname.split("_")
                        detectcolor=image_color[-1]
                        Camera6_Roi_Color_List.append(detectcolor)
                        Camera6_Roi_Coordinate_List.append([xmin,ymin,xmax,ymax])
  
                    if "roi_front_indicator" in labelname:
                        image_color_front_indicator=labelname.split("_")
                        detectcolor_front_color=image_color_front_indicator[-1]

                        #crop_Front_indcaitor_data=image[ymin:ymin, xmin:xmin]
                        cropped_image = image[ymin:ymax, xmin:xmax]


                        results = model_5.predict(cropped_image,conf=0.5)
                        Front_Indicator_RH_Status_Coordiante_List.append([xmin,ymin,xmax,ymax])
                        for r in results:
                            boxes = r.boxes  # Boxes object for bbox outputs
                            masks = r.masks  # Masks object for segment masks outputs

                        if masks is not None:
                            masks = masks.data.cpu()
                            
                            for seg, box in zip(masks.data.cpu().numpy(), boxes):
                                labelname = class_names_crop[int(box.cls)]
                                if "front_indicator_lh" in labelname or "front_indicator_rh" in labelname:
                                    if variant in labelname:
                                        Front_Indicator_RH_Status="OK"
                                    else:
                                        Front_Indicator_RH_Status="NOTOK"

                    
                    if "neck_piece" in labelname  and Neck_Piece_Status=="":
                        Neck_Piece_Status_Coordinate_List.append([xmin,ymin,xmax,ymax])
                        if  varient in labelname:
                            Neck_Piece_Status="OK"
                           
                        else:
                            color=(0,0,255)
                            Neck_Piece_Status="NOTOK"
                
                            
                    if "front_decal" in labelname:
                        if  varient in labelname:
                            frontdecal_Status_Coordinate_List.append([xmin,ymin,xmax,ymax])
                            frontdecal_Status="OK"
                            cv2.rectangle(image, (xmin, ymin), (xmax, ymax),color , 2)
                            cv2.putText(image, f"OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        else:
                            color=(0,0,255)
                            frontdecal_Status_Coordinate_List.append([xmin,ymin,xmax,ymax])
                            frontdecal_Status="NOTOK"
                            cv2.rectangle(image, (xmin, ymin), (xmax, ymax),color , 2)
                            cv2.putText(image, f"NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)

                    if "instrument_cluster_" in labelname and Instrument_Cluster_Status=="":

                        Instrument_Cluster_Status_Coordinate_List.append([xmin,ymin,xmax,ymax])
                        ixmin,ixmax,iymin,iymax=xmin,xmax,ymin,ymax
                        if  varient in labelname:
                            Instrument_Cluster_Status="OK"
                            # cv2.rectangle(image, (xmin, ymin), (xmax, ymax),color , 2)
                            # cv2.putText(image, f"Ok", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        else:
                            color=(0,0,255)
                            Instrument_Cluster_Status="NOTOK"
                         
                 
                    if ( "control_switch_lh" in labelname  and Control_Switch_LH_Status=="") :
                        Control_Switch_LH_Status_Coordainate_List.append([xmin,ymin,xmax,ymax])
                        if  varient in labelname :
                            Control_Switch_LH_Status="OK"
                            # cv2.rectangle(image, (xmin, ymin), (xmax, ymax),color , 2)
                            # cv2.putText(image, f"OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        else:
                            color=(0,0,255)
                            Control_Switch_LH_Status="NOTOK"

                    
                    if ("control_switch_rh" in labelname  and Control_Switch_RH_Status==""):
                        Control_Switch_RH_Status_Coordainate_List.append([xmin,ymin,xmax,ymax])
                        if  varient in labelname :
                            Control_Switch_RH_Status="OK"
                        else:
                            color=(0,0,255)
                            Control_Switch_RH_Status="NOTOK"
                    
                    if "side_rail_rh" in labelname or "side_rail_lh" in labelname:
                        SIDE_RAIL_RH_Status_LIST.append([xmin,ymin,xmax,ymax])
                        SIDE_RAIL_RH_Status="OK"
                        # cv2.rectangle(image, (xmin, ymin), (xmax, ymax),color , 2)
                        # cv2.putText(image, f"OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        image_color=labelname.split("_")
                        Side_Rail_RH_Color=image_color[-1]
                      
                if images=="CAM7.jpg":
                    headlamp_ymin,headlamp_ymax,headlamp_xmin,headlamp_xmax=1000,1500,1400,2000
                    motor_ymin,motor_ymax,motor_xmin,motor_xmax=1400,2000,1400,1900
                    if "roi" in labelname:
                        image_color=labelname.split("_")
                        detectcolor=image_color[-1]
                        headlampcolorfalg=True
                   
                    if "headlamp" in labelname:
                        Hand_Lamp_Statsu_Coordiante_List.append([headlamp_xmin,headlamp_ymin,headlamp_xmax,headlamp_ymax])
                        if varient in labelname:
                            Head_Lamp_Status="OK"
                            if headlampcolorfalg==True:
                                break
                        else:
                            color=(0,255,255)
                            Head_Lamp_Status="NOTOK"
                            if headlampcolorfalg==True:
                                break
                    if headlampcolorfalg==True and Head_Lamp_Status!="":
                        break
                    
                    if "driver_motor" in labelname :
                        Driver_motor_Status_Coordinate_List.append([motor_xmin,motor_ymin,motor_xmax,motor_ymax])
                        Driver_motor_Status="OK"

                if images=="CAM8.jpg":
                    if "roi" in labelname:
                        image_color=labelname.split("_")
                        detectcolor=image_color[-1]
                    if  ("rear_indicator_lh" in labelname or "rear_indicator_rh" in labelname and Rear_Indicator_LH_Status==""):
                        cv2.rectangle(image, (xmin, ymin), (xmax, ymax),color , 2)
                        cv2.putText(image, labelname, (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        #Rear_Indicator_LH_Status_Coordainate_List.append([xmin, ymin, xmax, ymax])
                        #Rear_Indicator_LH_Status="OK"
                        #split_varinat=labelname.split("_")
                        #Rear_Indicator_LH_Variant=split_varinat[0]
                                                

                    if "rear_panel" in labelname :
                        cv2.rectangle(image, (xmin, ymin), (xmax, ymax),color , 2)
                        cv2.putText(image, labelname, (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        # Rear_Panel_Status_Coordainate_List.append([xmin,ymin,xmax,ymax])
                        # Rear_Panel_Status="OK"
                        # split_varinat=labelname.split("_")
                        # Rear_Panel_Variant=split_varinat[0]
                        
                    if "rear_decal" in labelname:
                        cv2.rectangle(image, (xmin, ymin), (xmax, ymax),color , 2)
                        cv2.putText(image, labelname, (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        # reardecal_Status_Coordinate_List.append([xmin,ymin,xmax,ymax])
                        # reardecal_Status="OK"
                        # split_varinat=labelname.split("_")
                        # Rear_Decal_Variant=split_varinat[0]
                           
            if images=="CAM3.jpg":
                if Control_Switch_LH_Status=="NOTOK":
                    Control_Switch_RH_Status="NOTOK"
                if Control_Switch_LH_Status=="NOTOK" and Control_Switch_RH_Status=="NOTOK":
                    Instrument_Cluster_Status="NOTOK"
            
            if images=="CAM1.jpg":
                if missing_rear_indicator_lh_Falg==True:
                    Rear_Indicator_LH_Status=""
                if missing_rear_panel_Falg==True:
                    Rear_Panel_Status=""

            if images=="CAM2.jpg":
                if missing_rear_indicator_rh_Flag==True:
                    Rear_Indicator_RH_Status=""
                if missing_rear_panel_Falg==True:
                    Rear_Panel_Status=""

            if images=="CAM6.jpg":
                detectcolor = {}
                coordinate = Instrument_Cluster_Status_Coordinate_List[0]
                xmin,ymin,xmax,ymax = coordinate[0],coordinate[1],coordinate[2],coordinate[3]
                cx = (xmin+xmax)//2
                cy = (ymin+ymax)//2
                for i,coordinate in enumerate(Camera6_Roi_Coordinate_List):
                    xmin,ymin,xmax,ymax = coordinate[0],coordinate[1],coordinate[2],coordinate[3]
                    if (cx > xmin and cx < xmax) and (cy > ymin and cy < ymax):
                        detectcolor["cluster_inner"] = Camera6_Roi_Color_List[i]
                        break
                coordinate = Neck_Piece_Status_Coordinate_List[0]
                xmin,ymin,xmax,ymax = coordinate[0],coordinate[1],coordinate[2],coordinate[3]
                cx = (xmin+xmax)//2
                cy = (ymin+ymax)//2
                for i,coordinate in enumerate(Camera6_Roi_Coordinate_List):
                    xmin,ymin,xmax,ymax = coordinate[0],coordinate[1],coordinate[2],coordinate[3]
                    if (cx > xmin and cx < xmax) and (cy > ymin and cy < ymax):
                        detectcolor["neck_piece"] = Camera6_Roi_Color_List[i]
                        break
                    
    except Exception as e:
        print(f"Error during inference: {e}")
        image=None 
    return image,color_varient,varient,Rear_Indicator_RH_Status,Rear_Panel_Status,Rear_Indicator_LH_Status,Instrument_Cluster_Status,Control_Switch_Status,Front_Indicator_LH_Status,Driver_motor_Status,Glove_Box_RH_Status,Neck_Piece_Status,Front_Indicator_RH_Status,Grab_Handle_Status,Head_Lamp_Status,detectcolor,detectcolor_front_color,Control_Switch_RH_Status,Control_Switch_LH_Status,reardecal_Status,frontdecal_Status,Rear_Indicator_LH_Status_Coordainate_List,Rear_Indicator_RH_Status_Coordainate_List,Rear_Panel_Status_Coordainate_List,Instrument_Cluster_Status_Coordinate_List,Control_Switch_RH_Status_Coordainate_List,Control_Switch_LH_Status_Coordainate_List,Front_Indicator_LH_Status_Coodainate_List,Front_Indicator_LH_Status_Coodainate_List,Glove_Box_RH_Coordinate_List,Driver_motor_Status_Coordinate_List,Neck_Piece_Status_Coordinate_List,Front_Indicator_RH_Status_Coordiante_List,frontdecal_Status_Coordinate_List,reardecal_Status_Coordinate_List,Grab_Handle_Status_Coordinate_List,Hand_Lamp_Statsu_Coordiante_List,SIDE_RAIL_LH_Status,SIDE_RAIL_RH_Status,SIDE_RAIL_LH_Status_LIST,SIDE_RAIL_RH_Status_LIST,Rear_Indicator_LH_Variant,Rear_Indicator_RH_Variant,Rear_Panel_Variant,Rear_Decal_Variant,Side_Rail_RH_Color,Side_Rail_LH_Color

def variant_detection(parameterobj, model,class_names,images):
    try:
        color_varient=None
        varient=None
        variant_list=[]
        image=cv2.imread(os.path.join(parameterobj.Raw_Images_path,images))
        height, width = image.shape[:2]

        if images=="CAM4.jpg":
            x = 480
            y = 1440
            w = 550
            h = 720
            end_x = min(x + w, width)
            end_y = min(y + h, height)
            start_x = max(x, 0)
            start_y = max(y, 0)
            image = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
            crop_image=image[start_y:end_y, start_x:end_x]
            results = model.predict(crop_image,conf=0.6)
        elif images=="CAM7.jpg":
            x = 1400
            y = 940
            w = 620
            h = 780
            end_x = min(x + w, width)
            end_y = min(y + h, height)
            start_x = max(x, 0)
            start_y = max(y, 0)
            crop_image=image[start_y:end_y, start_x:end_x]
            results = model.predict(crop_image,conf=0.6)
        else:
            results = model.predict(image,conf=0.5)

        for r in results:
            boxes = r.boxes  # Boxes object for bbox outputs
            masks = r.masks  # Masks object for segment masks outputs

        if masks is not None:
            masks = masks.data.cpu()
            for seg, box in zip(masks.data.cpu().numpy(), boxes):
                labelname = class_names[int(box.cls)]
                if "side_rail_rh" in labelname or "grab_handle" in labelname or "side_rail_lh" in labelname:
                    continue 
                if "pro" in labelname:
                    image_3_color=labelname.split("_")
                    # color_varient=image_3_color[-1]
                    varient=image_3_color[0]
                    variant_list.append(varient)
                    
                if "pre" in labelname:
                    image_3_color=labelname.split("_")
                   # color_varient=image_3_color[-1]
                    # color_varient=color_varient[0]
                    varient=image_3_color[0]
                    variant_list.append(varient)
                    
                if "urban" in labelname:
                    image_3_color=labelname.split("_")
                   # color_varient=image_3_color[-1]
                    # color_varient=color_varient[0]
                    varient=image_3_color[0]
                    variant_list.append(varient)

                if "3502" in labelname:
                    variant_list.append("3502")
                
                if "3503" in labelname:
                    variant_list.append("3503")

        varient=find_variant(variant_list)
                    
    except Exception as e:
        print(e)
        color_varient=None
        varient=None
    return varient

def color_Code_detection(parameterobj, model,class_names,images):
    try:
        color_varient=None
        varient=None
        color_list=[]
        image=cv2.imread(os.path.join(parameterobj.Raw_Images_path,images))
        height, width = image.shape[:2]

        if images=="CAM4.jpg":
            x = 480
            y = 1440
            w = 550
            h = 720
            end_x = min(x + w, width)
            end_y = min(y + h, height)
            start_x = max(x, 0)
            start_y = max(y, 0)
            image = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
            crop_image=image[start_y:end_y, start_x:end_x]
            results = model.predict(crop_image,conf=0.6)
        elif images=="CAM7.jpg":
            x = 1400
            y = 940
            w = 620
            h = 780
            end_x = min(x + w, width)
            end_y = min(y + h, height)
            start_x = max(x, 0)
            start_y = max(y, 0)
            crop_image=image[start_y:end_y, start_x:end_x]
            results = model.predict(crop_image,conf=0.6)
        else:
            results = model.predict(image,conf=0.5)
        
        for r in results:
            boxes = r.boxes  # Boxes object for bbox outputs
            masks = r.masks  # Masks object for segment masks outputs
        
        if masks is not None:
            masks = masks.data.cpu()
            for seg, box in zip(masks.data.cpu().numpy(), boxes):
                labelname = class_names[int(box.cls)]
                if "roi" in labelname:
                    image_3_color=labelname.split("_")
                    color_varient=image_3_color[-1]
                    if "blue" in color_varient:
                        color_varient = "blue"
                    color_list.append(color_varient)
        color_varient=find_color(color_list)
                        # varient=image_3_color[0]
                    
    except Exception as e:
        print(e)
        color_varient=None
        varient=None
    return color_varient

def color_Code_detection_CAM3_CAM6_FRONT(parameterobj, model,class_names,images):
    try:
        color_varient=None
        varient=None
        image=cv2.imread(os.path.join(parameterobj.Raw_Images_path,images))
        results = model.predict(image,conf=0.5)
        for r in results:
                boxes = r.boxes  # Boxes object for bbox outputs
                masks = r.masks  # Masks object for segment masks outputs
        if masks is not None:
            masks = masks.data.cpu()
            for seg, box in zip(masks.data.cpu().numpy(), boxes):
                labelname = class_names[int(box.cls)]
                if "roi_front_indicator" in labelname:
                    image_3_color=labelname.split("_")
                    color_varient=image_3_color[-1]
                    # varient=image_3_color[0]
                    
    except Exception as e:
        print(e)
        color_varient=None
        varient=None
    return color_varient

def find_color(colorlist):
    try:
        counter = Counter(colorlist)
    
        # Find the string with the highest frequency
        most_common = counter.most_common(1)  # Get the most common item as a list of (string, count)
        if most_common:
            return most_common[0][0]  # Return the string with the highest frequency
         # If the list is empty, return None
        else:
            return None
    except Exception as e:
        print(e)
        return None 
        

def find_variant(variantlist):
    try:
        urban_variant = ""
        counter = Counter(variantlist)
        if "3503" in variantlist:
            urban_variant = "3503"
        elif "3502" in variantlist:
            urban_variant = "3502"
        # Find the string with the highest frequency
        most_common = counter.most_common(1)  # Get the most common item as a list of (string, count)
        if most_common:
            if urban_variant != "":
                return most_common[0][0],urban_variant
            else:
                return most_common[0][0]
                 # Return the string with the highest frequency
         # If the list is empty, return None
        else:
            return None
    except Exception as e:
        print(e)
        return None 
    
def find_variant2(variantlist):
    try:
        counter = Counter(variantlist)
        
        # Find the string with the highest frequency
        most_common = counter.most_common(1)  # Get the most common item as a list of (string, count)
        if most_common:
            return most_common[0][0]
            # Return the string with the highest frequency
         # If the list is empty, return None
        else:
            return None
    except Exception as e:
        print(e)
        return None 

# Convert all NumPy arrays to lists before saving
def convert_ndarray_to_list(data):
    try:
        for key, value in data.items():
            if isinstance(value, np.ndarray):
                data[key] = value.tolist()  # Convert NumPy array to list
        return data
    except Exception as e:
        print(e)
        return None
def main():
    try:
        #call shell script
        # subprocess.run(['bash', script_path])
        logging.log(level=1,msg=f"main function start")
        # subprocess.run(['bash', script_path], env={"DISPLAY": ":0"}, stderr=subprocess.DEVNULL)

        # Initialize the Parameter object to access the XML configurations
        parameterobj = Parameter_DATABASE_CONNECTION()
      #  parameterobj.logs_entry("ERROR","Critical","ALGORITHM","VISION: Main Function")
        
        # Load YOLO model using the model paths from the config
        model1 = YOLO(parameterobj.modelpath_1)  # Load the YOLO model using model path 1
        class_names_1 = model1.names
        model2 = YOLO(parameterobj.modelpath_2)  # Load the YOLO model using model path 1
        class_names_2 = model2.names
        model3 = YOLO(parameterobj.modelpath_3)  # Load the YOLO model using model path 1
        class_names_3 = model3.names
        model_CROP = YOLO(parameterobj.modelpath_CROP)  # Load the YOLO model using model path 1
        class_names_CROP = model_CROP.names
        model_5 = YOLO(parameterobj.Model5) 
        class_names_5 = model_5.names

        model_6 = YOLO(parameterobj.Model6) 
        class_names_6 = model_6.names

        kitnumber=""
        color_Code=""
        previouskitnumber=0
        cam1_color=""
        cam2_color=""
        cam3_color=""
        color_list=[]
        vairant_list=[]
        current_json_path="JSON/current.json"
        previous_json_path="JSON/Previous.json"

        with open(current_json_path, "r") as file:
            current_json_data = json.load(file)
        with open(previous_json_path, "r") as file:
            previous_json_data = json.load(file)
        
        while True:
            try:
                #check raw image folder has 10 images 
                if len(os.listdir(parameterobj.Raw_Images_path))==10:
                    color_varient=""
                    varient=""
                    Instrument_Cluster=""
                    Control_Switch=""
                    Front_Indicator_LH=""
                    Rear_Indicator_LH=""
                    Rear_Indicator_RH=""
                    Rear_Panel=""
                    # Glove_Box_LH=""
                    Driver_motor=""
                    Glove_Box_RH=""
                    Neck_Piece=""
                    Front_Indicator_RH=""
                    Head_Lamp=""
                    Grab_Handle=""
                    Rear_Panel_Status=""
                    cam2reardecal_Status_current=""
                    Rear_Panel_Status_current=""
                    Rear_Indicator_LH_Status_current=""
                    Rear_Indicator_RH_Status_Current=""
                    CAM3Grab_Handle=""
                    #cam status
                    CAM1_STATUS=""
                    CAM2_STATUS=""
                    CAM3_STATUS=""
                    CAM4_STATUS=""
                    CAM5_STATUS=""
                    CAM6_STATUS=""
                    CAM7_STATUS=""
                    CAM8_STATUS="OK"
                    color_Code=""
                    cam1_reardecal_Status_current=""
                    cam2reardecal_Status_current=""
                    cam2_Current_reardecal_Status_Coordinate_List=""
                    Current_Rear_Indicator_LH_Status_Coordainate_List=""
                    Current_Rear_Panel_Status_Coordainate_List=""
                    Current_reardecal_Status_Coordinate_List=""
                    Current_Rear_Indicator_RH_Status_Coordainate_List=""
                    cam2_Current_reardecal_Status_Coordinate_List=""
                    Rear_Panel_1=""
                    Rear_Panel_2=""
                    reardecalstatus=""
                    frontdecalstatus=""
                    frontdecal=""
                    Control_Switch_LH_Status=""
                    Control_Switch_RH_Status=""
                    variant=""
                    color_list=[]
                    vairant_list=[]
                    cam5_variant=""
                    starttime=int(time.time()*1000)
                    
                    #perform the ocr
                    if os.path.exists(os.path.join(parameterobj.Raw_Images_path,"CAM9.jpg")):
                        cam9images=cv2.imread(os.path.join(parameterobj.Raw_Images_path,"CAM9.jpg"))
                        #crop image
                        #crop_cam9_images=cam9images[116:483,303:896]
                        try:
                            crop_cam9_images=cam9images[0:300,400:900]
                            reader = easyocr.Reader(['en'])
                            result = reader.readtext(crop_cam9_images)
                        
                            if len(result)!=0:
                                if result[0][1]=="01z":
                                    result="017"
                                else:
                                    kitnumber=int(result[0][1])
                                    previouskitnumber=int(kitnumber)
                                    kitnumber=str(kitnumber)
                                    print(kitnumber)
                                    if (os.path.exists("/home/etpl/CHETAK/Algorithm/kitnumber_data.txt")) is False:
                                        with open("/home/etpl/Ckitnumber_dataHETAK/Algorithm/kitnumber_data.txt",'w') as file:
                                            file.write(str(kitnumber))
                                            file.close()
                                    else:
                                        with open("/home/etpl/CHETAK/Algorithm/kitnumber_data.txt",'w') as file:
                                            file.write(str(kitnumber))
                                            file.close()

                            else:
                                
                                kitnumber=previouskitnumber+1
                                previouskitnumber=int(kitnumber)
                                kitnumber=str(kitnumber)
                                with open("/home/etpl/CHETAK/Algorithm/kitnumber_data.txt",'w') as file:
                                    file.write(str(kitnumber))
                                    file.close()
                        except Exception as e:
                            print(e)
                            parameterobj.logs_entry("ERROR","Critical","ALGORITHM","VISION: KIOS_OCR")
                            logging.error(f"kitnumber ocr error{e}")
                            Today_Date= datetime.datetime.now().strftime("%d-%m-%Y")
                            Today_Date_folder=os.path.join(parameterobj.Inferences_images_path,Today_Date)
                            if not os.path.exists(Today_Date_folder):
                                os.makedirs(Today_Date_folder)
                            kitnumber_savename=str((f"{kitnumber}_{int(time.time()*1000)}"))
                            kitnumberfolder=os.path.join(Today_Date_folder,kitnumber_savename)
                            if not os.path.exists(kitnumberfolder):
                                os.makedirs(kitnumberfolder)
                    try: 
                        Today_Date= datetime.datetime.now().strftime("%d-%m-%Y")
                        Today_Date_folder=os.path.join(parameterobj.Inferences_images_path,Today_Date)
                        if not os.path.exists(Today_Date_folder):
                            os.makedirs(Today_Date_folder)
                        kitnumber_savename=str((f"{kitnumber}_{int(time.time()*1000)}"))
                        kitnumberfolder=os.path.join(Today_Date_folder,kitnumber_savename)
                        if not os.path.exists(kitnumberfolder):
                            os.makedirs(kitnumberfolder)
                    except Exception as e:
                        print(e)
                        kitnumber_savename=1
                        #kitnumber_savename=str(int(f"{kitnumber}_{time.time()*1000}"))
                        # kitnumberfolder=os.path.join(Today_Date_folder,kitnumber_savename)
                        kitnumber_savename=str((f"{kitnumber}_{int(time.time()*1000)}"))
                        if not os.path.exists(kitnumberfolder):
                            os.makedirs(kitnumberfolder)

                    try: 
                        Today_Date= datetime.datetime.now().strftime("%d-%m-%Y")
                        Backup_Today_Date_folder=os.path.join(parameterobj.RAW_Backup_images_path,Today_Date)
                        if not os.path.exists(Backup_Today_Date_folder):
                            os.makedirs(Backup_Today_Date_folder)
                        kitnumber_backup=str((f"{kitnumber}_{int(time.time()*1000)}"))
                        Backup_kitnumberfolder=os.path.join(Backup_Today_Date_folder,kitnumber_backup)
                        if not os.path.exists(Backup_kitnumberfolder):
                            os.makedirs(Backup_kitnumberfolder)
                    except Exception as e:
                        print(e)
                        Backup_kitnumberfolder=1
                        if not os.path.exists(Backup_kitnumberfolder):
                            os.makedirs(Backup_kitnumberfolder)

                    try: 
                        Today_Date= datetime.datetime.now().strftime("%d-%m-%Y")
                        NOTOK_Today_Date_folder=os.path.join(parameterobj.NOTOKIMAGE,Today_Date)
                        if not os.path.exists(NOTOK_Today_Date_folder):
                            os.makedirs(NOTOK_Today_Date_folder)
                        kitnumber_backup=str((f"{kitnumber}_{int(time.time()*1000)}"))
                        NOTOK_kitnumberfolder=os.path.join(NOTOK_Today_Date_folder,kitnumber_backup)
                        if not os.path.exists(NOTOK_kitnumberfolder):
                            os.makedirs(NOTOK_kitnumberfolder)
                    except Exception as e:
                        print(e)
                        NOTOK_kitnumberfolder=1
                        if not os.path.exists(NOTOK_kitnumberfolder):
                            os.makedirs(NOTOK_kitnumberfolder)
                    # kitnumber folder check it present or not and find color and variant
                    if os.path.exists(kitnumberfolder):
                        for images in os.listdir(parameterobj.Raw_Images_path):
                            if images=="CAM8.jpg":
                                continue
                            if images=="CAM9.jpg":
                                continue
                            if images=="CAM1.jpg":
                                cam1_color=color_Code_detection(parameterobj,model1,class_names_1,images)
                                cam1_variant=variant_detection(parameterobj,model1,class_names_1,images)
                                if cam1_color !=None:
                                    color_list.append(cam1_color)
                                if cam1_variant!=None:
                                    vairant_list.append(cam1_variant)
                            if images=="CAM2.jpg":
                                cam2_color=color_Code_detection(parameterobj,model1,class_names_1,images)
                                cam2_variant=variant_detection(parameterobj,model1,class_names_1,images)
                                if cam2_color!=None:
                                    color_list.append(cam2_color)
                                if cam2_variant!=None:
                                    vairant_list.append(cam2_variant)
                            if images=="CAM3.jpg":
                                cam3_color=color_Code_detection(parameterobj,model2,class_names_2,images)
                                cam3_front_Color=color_Code_detection_CAM3_CAM6_FRONT(parameterobj,model2,class_names_2,images)
                                cam3_variant=variant_detection(parameterobj,model2,class_names_2,images)
                                # later be continue removed
                                
                                if cam3_color!=None:
                                    color_list.append(cam3_color)
                                if cam3_variant!=None:
                                    vairant_list.append(cam3_variant)
                            if images=="CAM6.jpg":
                                cam6_color=color_Code_detection(parameterobj,model2,class_names_2,images)
                                cam6_front_Color=color_Code_detection_CAM3_CAM6_FRONT(parameterobj,model2,class_names_2,images)
                                cam6_variant=variant_detection(parameterobj,model2,class_names_2,images)
                                # later be continue removed
                                if cam6_color!=None:
                                    color_list.append(cam6_color)
                                if cam6_variant!=None:
                                    if len(cam6_variant) == 2:
                                        vairant_list.append(cam6_variant[0])
                                        vairant_list.append(cam6_variant[1])
                                    else:
                                        vairant_list.append(cam6_variant[0])
                                        vairant_list.append("3503")
                            if images=="CAM4.jpg":
                                cam4_color=color_Code_detection(parameterobj,model3,class_names_3,images)
                                cam4_variant=variant_detection(parameterobj,model3,class_names_3,images)
                                if cam4_color!=None:
                                    color_list.append(cam4_color)
                                # if cam4_variant!=None:
                                #     vairant_list.append(cam4_variant)
                            if images=="CAM5.jpg":
                                cam5_color=color_Code_detection(parameterobj,model3,class_names_3,images)
                                cam5_variant=variant_detection(parameterobj,model3,class_names_3,images)
                                if cam5_color!=None:
                                    color_list.append(cam5_color)
                                if cam5_variant!=None:
                                    vairant_list.append(cam5_variant)
                            if images=="CAM7.jpg":
                                cam7_color=color_Code_detection(parameterobj,model_CROP,class_names_CROP,images)
                                cam7_variant=variant_detection(parameterobj,model_CROP,class_names_CROP,images)
                                if cam7_color!=None:
                                    color_list.append(cam7_color)
                                if cam7_variant!=None:
                                    vairant_list.append(cam7_variant)
                        
                        color_Code=find_color(color_list)
                        variant=find_variant2(vairant_list)
                        print("--------------------------------------------------------------------",color_list)
                        # after getting color and varaint of kit check object color and varaint is correct
                        passcamera4 = False
                        passcamera7 = False
                        for images in os.listdir(parameterobj.Raw_Images_path):
                            if  images == "CAM1.jpg":
                                resizedimage,color_varient,varient,Rear_Indicator_RH_Status,Rear_Panel_Status,Rear_Indicator_LH_Status,Instrument_Cluster_Status,Control_Switch_Status,Front_Indicator_LH_Status,Driver_motor_Status,Glove_Box_RH_Status,Neck_Piece_Status,Front_Indicator_RH_Status,Grab_Handle_Status,Head_Lamp_Status,detectcolor,detectcolor_front_color,Control_Switch_RH_Status,Control_Switch_LH_Status,reardecal_Status,frontdecal_Status,Rear_Indicator_LH_Status_Coordainate_List,Rear_Indicator_RH_Status_Coordainate_List,Rear_Panel_Status_Coordainate_List,Instrument_Cluster_Status_Coordinate_List,Control_Switch_RH_Status_Coordainate_List,Control_Switch_LH_Status_Coordainate_List,Front_Indicator_LH_Status_Coodainate_List,Front_Indicator_LH_Status_Coodainate_List,Glove_Box_RH_Coordinate_List,Driver_motor_Status_Coordinate_List,Neck_Piece_Status_Coordinate_List,Front_Indicator_RH_Status_Coordiante_List,frontdecal_Status_Coordinate_List,reardecal_Status_Coordinate_List,Grab_Handle_Status_Coordinate_List,Hand_Lamp_Statsu_Coordiante_List,SIDE_RAIL_LH_Status,SIDE_RAIL_RH_Status,SIDE_RAIL_LH_Status_LIST,SIDE_RAIL_RH_Status_LIST,Rear_Indicator_LH_Variant,Rear_Indicator_RH_Variant,Rear_Panel_Variant,Rear_Decal_Variant,Side_Rail_RH_Color,Side_Rail_LH_Color=inference(parameterobj,model1,class_names_1,images,color_Code,variant)
                                Rear_Indicator_LH=Rear_Indicator_LH_Status
                                Rear_Panel=Rear_Panel_Status
                                detectcolor=detectcolor
                                cam1data=resizedimage
                                if detectcolor !=color_Code:
                                    cam1color=cam2_color
                                else:
                                    cam1color=detectcolor
                                Current_Rear_Indicator_LH_Variant=Rear_Indicator_LH_Variant
                                Current_Rear_Panel_Variant=Rear_Panel_Variant
                                Current_Rear_Decal_Variant=Rear_Decal_Variant
                               
                                if Rear_Indicator_LH_Status=="OK" :
                                    xmin,ymin,xmax,ymax=Rear_Indicator_LH_Status_Coordainate_List[0][0],Rear_Indicator_LH_Status_Coordainate_List[0][1],Rear_Indicator_LH_Status_Coordainate_List[0][2],Rear_Indicator_LH_Status_Coordainate_List[0][3]
                                    Rear_Indicator_LH_Status_current="Present"
                                    Current_Rear_Indicator_LH_Status_Coordainate_List=Rear_Indicator_LH_Status_Coordainate_List
                                if Rear_Panel_Status=="OK":
                                    xmin,ymin,xmax,ymax=Rear_Panel_Status_Coordainate_List[0][0],Rear_Panel_Status_Coordainate_List[0][1],Rear_Panel_Status_Coordainate_List[0][2],Rear_Panel_Status_Coordainate_List[0][3]
                                    Rear_Panel_Status_current="Present"
                                    Current_Rear_Panel_Status_Coordainate_List=Rear_Panel_Status_Coordainate_List
                                if reardecal_Status=="OK":
                                    xmin,ymin,xmax,ymax=reardecal_Status_Coordinate_List[0][0],reardecal_Status_Coordinate_List[0][1],reardecal_Status_Coordinate_List[0][2],reardecal_Status_Coordinate_List[0][3]
                                    reardecal_Status_current="Present"
                                    cam1_reardecal_Status_current="Present"
                                    Current_reardecal_Status_Coordinate_List=reardecal_Status_Coordinate_List


                            if  images == "CAM2.jpg":
                                resizedimage,color_varient,varient,Rear_Indicator_RH_Status,Rear_Panel_Status,Rear_Indicator_LH_Status,Instrument_Cluster_Status,Control_Switch_Status,Front_Indicator_LH_Status,Driver_motor_Status,Glove_Box_RH_Status,Neck_Piece_Status,Front_Indicator_RH_Status,Grab_Handle_Status,Head_Lamp_Status,detectcolor,detectcolor_front_color,Control_Switch_RH_Status,Control_Switch_LH_Status,reardecal_Status,frontdecal_Status,Rear_Indicator_LH_Status_Coordainate_List,Rear_Indicator_RH_Status_Coordainate_List,Rear_Panel_Status_Coordainate_List,Instrument_Cluster_Status_Coordinate_List,Control_Switch_RH_Status_Coordainate_List,Control_Switch_LH_Status_Coordainate_List,Front_Indicator_LH_Status_Coodainate_List,Front_Indicator_LH_Status_Coodainate_List,Glove_Box_RH_Coordinate_List,Driver_motor_Status_Coordinate_List,Neck_Piece_Status_Coordinate_List,Front_Indicator_RH_Status_Coordiante_List,frontdecal_Status_Coordinate_List,reardecal_Status_Coordinate_List,Grab_Handle_Status_Coordinate_List,Hand_Lamp_Statsu_Coordiante_List,SIDE_RAIL_LH_Status,SIDE_RAIL_RH_Status,SIDE_RAIL_LH_Status_LIST,SIDE_RAIL_RH_Status_LIST,Rear_Indicator_LH_Variant,Rear_Indicator_RH_Variant,Rear_Panel_Variant,Rear_Decal_Variant,Side_Rail_RH_Color,Side_Rail_LH_Color=inference(parameterobj,model1,class_names_1,images,color_Code,variant)
                                Rear_Indicator_RH=Rear_Indicator_RH_Status
                                Rear_Panel_2_Status=Rear_Panel_Status
                                detectcolor=detectcolor
                                cam2data=resizedimage
                                cam2color=detectcolor
                                Current_Rear_Indicator_RH_Variant=Rear_Indicator_RH_Variant
                                Current_Rear_Panel_Variant=Rear_Panel_Variant
                                Cam2_Current_Rear_Decal_Variant=Rear_Decal_Variant
                
                                if Rear_Indicator_RH_Status=="OK":
                                    xmin,ymin,xmax,ymax=Rear_Indicator_RH_Status_Coordainate_List[0][0],Rear_Indicator_RH_Status_Coordainate_List[0][1],Rear_Indicator_RH_Status_Coordainate_List[0][2],Rear_Indicator_RH_Status_Coordainate_List[0][3]
                                    Rear_Indicator_RH_Status_Current="Present"
                                    Current_Rear_Indicator_RH_Status_Coordainate_List=Rear_Indicator_RH_Status_Coordainate_List

                                if reardecal_Status=="OK":
                                    xmin,ymin,xmax,ymax=reardecal_Status_Coordinate_List[0][0],reardecal_Status_Coordinate_List[0][1],reardecal_Status_Coordinate_List[0][2],reardecal_Status_Coordinate_List[0][3]
                                    cam2reardecal_Status_current="Present"
                                    cam2_Current_reardecal_Status_Coordinate_List=reardecal_Status_Coordinate_List
                                
                                    
                            if images == "CAM3.jpg":
                                resizedimage,color_varient,varient,Rear_Indicator_RH_Status,Rear_Panel_Status,Rear_Indicator_LH_Status,Instrument_Cluster_Status,Control_Switch_Status,Front_Indicator_LH_Status,Driver_motor_Status,Glove_Box_RH_Status,Neck_Piece_Status,Front_Indicator_RH_Status,Grab_Handle_Status,Head_Lamp_Status,detectcolor,detectcolor_front_color,Control_Switch_RH_Status,Control_Switch_LH_Status,reardecal_Status,frontdecal_Status,Rear_Indicator_LH_Status_Coordainate_List,Rear_Indicator_RH_Status_Coordainate_List,Rear_Panel_Status_Coordainate_List,Instrument_Cluster_Status_Coordinate_List,Control_Switch_RH_Status_Coordainate_List,Control_Switch_LH_Status_Coordainate_List,Front_Indicator_LH_Status_Coodainate_List,Front_Indicator_LH_Status_Coodainate_List,Glove_Box_RH_Coordinate_List,Driver_motor_Status_Coordinate_List,Neck_Piece_Status_Coordinate_List,Front_Indicator_RH_Status_Coordiante_List,frontdecal_Status_Coordinate_List,reardecal_Status_Coordinate_List,Grab_Handle_Status_Coordinate_List,Hand_Lamp_Statsu_Coordiante_List,SIDE_RAIL_LH_Status,SIDE_RAIL_RH_Status,SIDE_RAIL_LH_Status_LIST,SIDE_RAIL_RH_Status_LIST,Rear_Indicator_LH_Variant,Rear_Indicator_RH_Variant,Rear_Panel_Variant,Rear_Decal_Variant,Side_Rail_RH_Color,Side_Rail_LH_Color=inference(parameterobj,model2,class_names_2,images,color_Code,variant,model_5,class_names_5)
                                # Instrument_Cluster=Instrument_Cluster_Status
                                # Control_Switch=Control_Switch_Status
                                Front_Indicator_LH=Front_Indicator_LH_Status
                                detectcolor=detectcolor
                                Grab_Handle_Status=Grab_Handle_Status
                                
                                if Grab_Handle_Status=="OK" :
                                    xmin,ymin,xmax,ymax=Grab_Handle_Status_Coordinate_List[0][0],Grab_Handle_Status_Coordinate_List[0][1],Grab_Handle_Status_Coordinate_List[0][2],Grab_Handle_Status_Coordinate_List[0][3]
                                    CAM3Grab_Handle="OK"
                                    color = (0, 255, 0)
                                    cv2.putText(resizedimage, f"Grab_Handle OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    if Grab_Handle_Status=="NOTOK":
                                        color = (0, 0, 255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        cv2.putText(resizedimage, f"Grab_Handle NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        #cv2.putText(resizedimage, "ABSENT_Grab_Handle", (150, 172 - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)
                                        CAM3Grab_Handle="NOTOK"
                                    else:
                                        CAM3Grab_Handle="MISSING"

                                if SIDE_RAIL_LH_Status=="OK":
                                    # colorverify_SIDERAIL=color_verfication(Side_Rail_LH_Color,color_Code)
                                    xmin,ymin,xmax,ymax=SIDE_RAIL_LH_Status_LIST[0][0],SIDE_RAIL_LH_Status_LIST[0][1],SIDE_RAIL_LH_Status_LIST[0][2],SIDE_RAIL_LH_Status_LIST[0][3]
                                    color = (0, 255, 0)
                                    SIDE_RAIL_LH="OK"
                                    cv2.putText(resizedimage, f"SIDE_RAIL_LH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                    
                                elif SIDE_RAIL_LH_Status=="MISSING":
                                    SIDE_RAIL_LH="MISSING"
                                
                                else:
                                    SIDE_RAIL_LH="MISSING"                                

                                        
                                if Front_Indicator_LH_Status=="OK":
                                    if detectcolor_front_color!="":
                                        # if detectcolor_front_color!=cam6_front_Color:
                                        #     detectcolor_front_color=cam6_front_Color
                                        if variant == "urban" and detectcolor_front_color == "green":
                                            detectcolor_front_color = "grey"
                                        colorverifrontCAM3=color_verfication(detectcolor_front_color,color_Code)
                                    else:
                                        colorverifrontCAM3=color_verfication(cam6_front_Color,color_Code)
                                    #colorverify=color_verfication(image_color_front_indicator,color_Code)
                                    xmin,ymin,xmax,ymax=Front_Indicator_LH_Status_Coodainate_List[0][0],Front_Indicator_LH_Status_Coodainate_List[0][1],Front_Indicator_LH_Status_Coodainate_List[0][2],Front_Indicator_LH_Status_Coodainate_List[0][3]
                                    if colorverifrontCAM3==True:
                                        color = (0, 255, 0)
                                        cv2.putText(resizedimage, f"Front_Indicator_LH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        Front_Indicator_LH="OK"
                                    else:
                                        color=(0,0,255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        Front_Indicator_LH="NOTOK"
                                        cv2.putText(resizedimage, f"Front_Indicator_LH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                       # cv2.putText(resizedimage, "Color_Mismatch_Front_Indicator_LH", (150, 152 - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)
                                        cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                                else:
                                    if Front_Indicator_LH_Status=="":
                                        Front_Indicator_LH="MISSING"
                                       
                                    else:
                                        xmin,ymin,xmax,ymax=Front_Indicator_LH_Status_Coodainate_List[0][0],Front_Indicator_LH_Status_Coodainate_List[0][1],Front_Indicator_LH_Status_Coodainate_List[0][2],Front_Indicator_LH_Status_Coodainate_List[0][3]
                                        color=(0,0,255)
                                        cv2.putText(resizedimage, f"Front_Indicator_LH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        Front_Indicator_LH="NOTOK"

                            if images =="CAM4.jpg":
                                resizedimage,color_varient,varient,Rear_Indicator_RH_Status,Rear_Panel_Status,Rear_Indicator_LH_Status,Instrument_Cluster_Status,Control_Switch_Status,Front_Indicator_LH_Status,Driver_motor_Status,Glove_Box_RH_Status,Neck_Piece_Status,Front_Indicator_RH_Status,Grab_Handle_Status,Head_Lamp_Status,detectcolor,detectcolor_front_color,Control_Switch_RH_Status,Control_Switch_LH_Status,reardecal_Status,frontdecal_Status,Rear_Indicator_LH_Status_Coordainate_List,Rear_Indicator_RH_Status_Coordainate_List,Rear_Panel_Status_Coordainate_List,Instrument_Cluster_Status_Coordinate_List,Control_Switch_RH_Status_Coordainate_List,Control_Switch_LH_Status_Coordainate_List,Front_Indicator_LH_Status_Coodainate_List,Front_Indicator_LH_Status_Coodainate_List,Glove_Box_RH_Coordinate_List,Driver_motor_Status_Coordinate_List,Neck_Piece_Status_Coordinate_List,Front_Indicator_RH_Status_Coordiante_List,frontdecal_Status_Coordinate_List,reardecal_Status_Coordinate_List,Grab_Handle_Status_Coordinate_List,Hand_Lamp_Statsu_Coordiante_List,SIDE_RAIL_LH_Status,SIDE_RAIL_RH_Status,SIDE_RAIL_LH_Status_LIST,SIDE_RAIL_RH_Status_LIST,Rear_Indicator_LH_Variant,Rear_Indicator_RH_Variant,Rear_Panel_Variant,Rear_Decal_Variant,Side_Rail_RH_Color,Side_Rail_LH_Color=inference(parameterobj,model_CROP,class_names_CROP,images,color_Code,variant)
                                if passcamera4 == False:
                                    Head_Lamp=Head_Lamp_Status
                                    Driver_motor=Driver_motor_Status
                                    detectcolor=detectcolor
                                colorverify=color_verfication(detectcolor,color_Code)

                                
                                if Head_Lamp=="OK" and len(Hand_Lamp_Statsu_Coordiante_List) != 0:
                                    xmin,ymin,xmax,ymax=Hand_Lamp_Statsu_Coordiante_List[0][0],Hand_Lamp_Statsu_Coordiante_List[0][1],Hand_Lamp_Statsu_Coordiante_List[0][2],Hand_Lamp_Statsu_Coordiante_List[0][3]
                                    Head_Lamp="OK"
                                    if colorverify==True:
                                        Head_Lamp="OK"
                                        color = (0, 255, 0)
                                        cv2.putText(resizedimage, f"Head_Lamp OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                    elif Head_Lamp == "OK" and colorverify == False:
                                        Head_Lamp="MISSING"
                                        cv2.putText(resizedimage, "ABSENT_Head_Lamp", (150, 153 - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)
                                    else:
                                        color = (0, 0, 255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        if passcamera4 == False:
                                            Head_Lamp="NOTOK"
                                        cv2.putText(resizedimage, f"Head_Lamp NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                
                                elif Head_Lamp=="NOTOK" and len(Hand_Lamp_Statsu_Coordiante_List) != 0:
                                    Head_Lamp="NOTOK"
                                    xmin,ymin,xmax,ymax=Hand_Lamp_Statsu_Coordiante_List[0][0],Hand_Lamp_Statsu_Coordiante_List[0][1],Hand_Lamp_Statsu_Coordiante_List[0][2],Hand_Lamp_Statsu_Coordiante_List[0][3]
                                    color = (0, 0, 255)
                                    cv2.putText(resizedimage, f"Head_Lamp NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    Head_Lamp="MISSING"
                                    cv2.putText(resizedimage, "ABSENT_Head_Lamp", (150, 153 - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)
                                    
                                if Driver_motor == "OK" and len(Driver_motor_Status_Coordinate_List) != 0:
                                    xmin,ymin,xmax,ymax=Driver_motor_Status_Coordinate_List[0][0],Driver_motor_Status_Coordinate_List[0][1],Driver_motor_Status_Coordinate_List[0][2],Driver_motor_Status_Coordinate_List[0][3]
                                    Driver_motor="OK"    
                                    color = (0, 255, 0)
                                    cv2.putText(resizedimage, f"Driver_motor_cover OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    cv2.putText(resizedimage, "ABSENT_Driver_motor_cover", (150, 200 - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)
                                    Driver_motor="MISSING"
                                
                                if Head_Lamp == "OK" and Driver_motor == "OK":
                                    passcamera7 = True
                                
                                cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)


                            if images =="CAM5.jpg":
                                resizedimage,color_varient,varient,Rear_Indicator_RH_Status,Rear_Panel_Status,Rear_Indicator_LH_Status,Instrument_Cluster_Status,Control_Switch_Status,Front_Indicator_LH_Status,Driver_motor_Status,Glove_Box_RH_Status,Neck_Piece_Status,Front_Indicator_RH_Status,Grab_Handle_Status,Head_Lamp_Status,detectcolor,detectcolor_front_color,Control_Switch_RH_Status,Control_Switch_LH_Status,reardecal_Status,frontdecal_Status,Rear_Indicator_LH_Status_Coordainate_List,Rear_Indicator_RH_Status_Coordainate_List,Rear_Panel_Status_Coordainate_List,Instrument_Cluster_Status_Coordinate_List,Control_Switch_RH_Status_Coordainate_List,Control_Switch_LH_Status_Coordainate_List,Front_Indicator_LH_Status_Coodainate_List,Front_Indicator_LH_Status_Coodainate_List,Glove_Box_RH_Coordinate_List,Driver_motor_Status_Coordinate_List,Neck_Piece_Status_Coordinate_List,Front_Indicator_RH_Status_Coordiante_List,frontdecal_Status_Coordinate_List,reardecal_Status_Coordinate_List,Grab_Handle_Status_Coordinate_List,Hand_Lamp_Statsu_Coordiante_List,SIDE_RAIL_LH_Status,SIDE_RAIL_RH_Status,SIDE_RAIL_LH_Status_LIST,SIDE_RAIL_RH_Status_LIST,Rear_Indicator_LH_Variant,Rear_Indicator_RH_Variant,Rear_Panel_Variant,Rear_Decal_Variant,Side_Rail_RH_Color,Side_Rail_LH_Color=inference(parameterobj,model3,class_names_3,images,color_Code,variant)
                                Glove_Box_RH=Glove_Box_RH_Status
                                detectcolor=detectcolor
                                colorverify=color_verfication(detectcolor,color_Code)
                                
                                if Glove_Box_RH=="OK" :
                                    xmin,ymin,xmax,ymax=Glove_Box_RH_Coordinate_List[0][0],Glove_Box_RH_Coordinate_List[0][1],Glove_Box_RH_Coordinate_List[0][2],Glove_Box_RH_Coordinate_List[0][3]
                                    if colorverify==True:
                    
                                        color = (0, 255, 0)
                                        cv2.putText(resizedimage, f"Glove_Box OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        Glove_Box_RH="OK"
                                    else:
                                        color = (0, 0, 255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        Glove_Box_RH=="NOTOK"
                                        cv2.putText(resizedimage, f"Glove_Box NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)

                                else:
                                    if Glove_Box_RH_Status!="":
                                        xmin,ymin,xmax,ymax=Glove_Box_RH_Coordinate_List[0][0],Glove_Box_RH_Coordinate_List[0][1],Glove_Box_RH_Coordinate_List[0][2],Glove_Box_RH_Coordinate_List[0][3]
                                        Glove_Box_RH="NOTOK"
                                        color = (0, 0, 255)
                                        cv2.putText(resizedimage, f"Glove_Box NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                                    else:
                                        Glove_Box_RH="MISSING"
                             
                            if images =="CAM6.jpg":
                                resizedimage,color_varient,varient,Rear_Indicator_RH_Status,Rear_Panel_Status,Rear_Indicator_LH_Status,Instrument_Cluster_Status,Control_Switch_Status,Front_Indicator_LH_Status,Driver_motor_Status,Glove_Box_RH_Status,Neck_Piece_Status,Front_Indicator_RH_Status,Grab_Handle_Status,Head_Lamp_Status,detectcolor,detectcolor_front_color,Control_Switch_RH_Status,Control_Switch_LH_Status,reardecal_Status,frontdecal_Status,Rear_Indicator_LH_Status_Coordainate_List,Rear_Indicator_RH_Status_Coordainate_List,Rear_Panel_Status_Coordainate_List,Instrument_Cluster_Status_Coordinate_List,Control_Switch_RH_Status_Coordainate_List,Control_Switch_LH_Status_Coordainate_List,Front_Indicator_LH_Status_Coodainate_List,Front_Indicator_LH_Status_Coodainate_List,Glove_Box_RH_Coordinate_List,Driver_motor_Status_Coordinate_List,Neck_Piece_Status_Coordinate_List,Front_Indicator_RH_Status_Coordiante_List,frontdecal_Status_Coordinate_List,reardecal_Status_Coordinate_List,Grab_Handle_Status_Coordinate_List,Hand_Lamp_Statsu_Coordiante_List,SIDE_RAIL_LH_Status,SIDE_RAIL_RH_Status,SIDE_RAIL_LH_Status_LIST,SIDE_RAIL_RH_Status_LIST,Rear_Indicator_LH_Variant,Rear_Indicator_RH_Variant,Rear_Panel_Variant,Rear_Decal_Variant,Side_Rail_RH_Color,Side_Rail_LH_Color=inference(parameterobj,model2,class_names_2,images,color_Code,variant,model_5,class_names_5)
                                Neck_Piece=Neck_Piece_Status
                                Front_Indicator_RH=Front_Indicator_RH_Status
                                detectcolor=detectcolor
                                frontdecal=frontdecal_Status
                                Instrument_Cluster=Instrument_Cluster_Status
                                Control_Switch_LH=Control_Switch_RH_Status
                                Control_Switch_RH=Control_Switch_RH_Status
                                
                                
                                if Neck_Piece=="OK":
                                    if "neck_piece" in detectcolor.keys():
                                        colorverify2=color_verfication(detectcolor["neck_piece"],color_Code)
                                    else:
                                        colorverify2 = False
                                    xmin,ymin,xmax,ymax=Neck_Piece_Status_Coordinate_List[0][0],Neck_Piece_Status_Coordinate_List[0][1],Neck_Piece_Status_Coordinate_List[0][2],Neck_Piece_Status_Coordinate_List[0][3]
                                    if colorverify2==True:
                                        Neck_Piece="OK"
                                        color = (0, 255, 0)
                                        cv2.putText(resizedimage, f"Neck_Piece OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                    else:
                                        Neck_Piece="NOTOK"
                                        color = (0, 0, 255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                                        cv2.putText(resizedimage, f"Neck_Piece NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)

                                else:
                                    if Neck_Piece=="":
                                        Neck_Piece="MISSING"
                                    
                                    else:
                                        xmin,ymin,xmax,ymax=Neck_Piece_Status_Coordinate_List[0][0],Neck_Piece_Status_Coordinate_List[0][1],Neck_Piece_Status_Coordinate_List[0][2],Neck_Piece_Status_Coordinate_List[0][3]
                                        Neck_Piece="NOTOK"
                                        color = (0, 0, 255)
                                        cv2.putText(resizedimage, f"Neck_Piece NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)

                                if Front_Indicator_RH=="OK":
                                    xmin,ymin,xmax,ymax=Front_Indicator_RH_Status_Coordiante_List[0][0],Front_Indicator_RH_Status_Coordiante_List[0][1],Front_Indicator_RH_Status_Coordiante_List[0][2],Front_Indicator_RH_Status_Coordiante_List[0][3]
                                    #colorverifront=color_verfication(detectcolor_front_color,color_Code)
                                    if detectcolor_front_color!="":
                                        colorverifront=color_verfication(detectcolor_front_color,color_Code)
                                    else:
                                        colorverifront=color_verfication(cam3_front_Color,color_Code)
                                    if colorverifront==True:
                                        Front_Indicator_RH="OK"
                                        color = (0, 255, 0)
                                        cv2.putText(resizedimage, f"Front_Indicator_RH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                    else:
                                        Front_Indicator_RH="NOTOK"
                                        color = (0, 0, 255)
                                        cv2.putText(resizedimage, f"Front_Indicator_RH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                                  
                                else:
                                    if Front_Indicator_RH=="":
                                        Front_Indicator_RH="MISSING"
                                       # cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                                    else:
                                        xmin,ymin,xmax,ymax=Front_Indicator_RH_Status_Coordiante_List[0][0],Front_Indicator_RH_Status_Coordiante_List[0][1],Front_Indicator_RH_Status_Coordiante_List[0][2],Front_Indicator_RH_Status_Coordiante_List[0][3]
                                        color = (0, 0, 255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        cv2.putText(resizedimage, f"Front_Indicator_RH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    
                                
                                if frontdecal_Status=="OK":
                                    xmin,ymin,xmax,ymax=frontdecal_Status_Coordinate_List[0][0],frontdecal_Status_Coordinate_List[0][1],frontdecal_Status_Coordinate_List[0][2],frontdecal_Status_Coordinate_List[0][3]
                                    frontdecal="OK"
                                    color = (0, 255, 0)
                                    cv2.putText(resizedimage, f"frontdecal OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    if frontdecal_Status!="":
                                        xmin,ymin,xmax,ymax=frontdecal_Status_Coordinate_List[0][0],frontdecal_Status_Coordinate_List[0][1],frontdecal_Status_Coordinate_List[0][2],frontdecal_Status_Coordinate_List[0][3]
                                        color = (0, 0, 255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        cv2.putText(resizedimage, f"frontdecal NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        frontdecal="NOTOK"
                                    else:
                                        frontdecal="MISSING"


                                if SIDE_RAIL_RH_Status=="OK":
                                    # colorverify_SIDERAIL=color_verfication(Side_Rail_RH_Color,color_Code)
                                    xmin,ymin,xmax,ymax=SIDE_RAIL_RH_Status_LIST[0][0],SIDE_RAIL_RH_Status_LIST[0][1],SIDE_RAIL_RH_Status_LIST[0][2],SIDE_RAIL_RH_Status_LIST[0][3]
                                    color = (0, 255, 0)
                                    SIDE_RAIL_RH="OK"
                                    cv2.putText(resizedimage, f"SIDE_RAIL_RH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    if SIDE_RAIL_RH_Status=="":
                                        SIDE_RAIL_RH="MISSING"
                                    else:
                                        SIDE_RAIL_RH="NOTOK"

                                if Instrument_Cluster=="OK":
                                    if "cluster_inner" in detectcolor.keys():
                                        colorverify1=color_verfication(detectcolor["cluster_inner"],color_Code)
                                    else:
                                        colorverify1 = False
                                    
                                    xmin,ymin,xmax,ymax=Instrument_Cluster_Status_Coordinate_List[0][0],Instrument_Cluster_Status_Coordinate_List[0][1],Instrument_Cluster_Status_Coordinate_List[0][2],Instrument_Cluster_Status_Coordinate_List[0][3]
                                    if colorverify1==True:
                                        color = (0, 255, 0)
                                        cv2.putText(resizedimage, f"Instrument_Cluster OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        Instrument_Cluster="OK"
                                    else:
                                        color=(0,0,255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        Instrument_Cluster="NOTOK"
                                        cv2.putText(resizedimage, f"Instrument_Cluster NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                       # cv2.putText(resizedimage, "Color_Mismatch_Instrument_Cluster", (150, 152 - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)
                                        cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                                else:
                                    if Instrument_Cluster=="":
                                        Instrument_Cluster="MISSING"
                                       # cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                                    else:
                                        if len(Instrument_Cluster_Status_Coordinate_List)!=0:
                                            xmin,ymin,xmax,ymax=Instrument_Cluster_Status_Coordinate_List[0][0],Instrument_Cluster_Status_Coordinate_List[0][1],Instrument_Cluster_Status_Coordinate_List[0][2],Instrument_Cluster_Status_Coordinate_List[0][3]
                                        else:
                                            xmin,ymin,xmax,ymax=248,356,1774,1160
                                        color=(0,0,255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        Instrument_Cluster="NOTOK"
                                        cv2.putText(resizedimage, f"Instrument_Cluster NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)

                                if Control_Switch_LH_Status=="OK":
                                    if "cluster_inner" in detectcolor.keys():
                                        colorverify1=color_verfication(detectcolor["cluster_inner"],color_Code)
                                    else:
                                        colorverify1 = False
                                    xmin,ymin,xmax,ymax=Control_Switch_LH_Status_Coordainate_List[0][0],Control_Switch_LH_Status_Coordainate_List[0][1],Control_Switch_LH_Status_Coordainate_List[0][2],Control_Switch_LH_Status_Coordainate_List[0][3]
                                    if colorverify1==True:
                                        Control_Switch_LH="OK"
                                        color = (0, 255, 0)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        cv2.putText(resizedimage, f"Control_Switch_LH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    else:
                                        Control_Switch_LH="NOTOK"
                                        color = (0, 0, 255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        cv2.putText(resizedimage, f"Control_Switch_LH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)

                                else:
                                    if Control_Switch_LH_Status!="":
                                        if len(Control_Switch_LH_Status_Coordainate_List)!=0:
                                            xmin,ymin,xmax,ymax=Control_Switch_LH_Status_Coordainate_List[0][0],Control_Switch_LH_Status_Coordainate_List[0][1],Control_Switch_LH_Status_Coordainate_List[0][2],Control_Switch_LH_Status_Coordainate_List[0][3]
                                        else:
                                            xmin,ymin,xmax,ymax=290,594,698,908
                                        color=(0,0,255)
                                        Control_Switch_LH="NOTOK"
                                        cv2.putText(resizedimage, f"Control_Switch_LH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                                    else:
                                        Control_Switch_LH="MISSING"
                                    

                                if Control_Switch_RH_Status=="OK":
                                    if "cluster_inner" in detectcolor.keys():
                                        colorverify1=color_verfication(detectcolor["cluster_inner"],color_Code)
                                    else:
                                        colorverify1 = False
                                    xmin,ymin,xmax,ymax=Control_Switch_RH_Status_Coordainate_List[0][0],Control_Switch_RH_Status_Coordainate_List[0][1],Control_Switch_RH_Status_Coordainate_List[0][2],Control_Switch_RH_Status_Coordainate_List[0][3]
                                    if colorverify1==True:
                                        Control_Switch_RH="OK"
                                        color = (0, 255, 0)
                                        cv2.putText(resizedimage, f"Control_Switch_RH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                    else:
                                        Control_Switch_RH="NOTOK"
                                        color = (0, 0, 255)
                                        cv2.putText(resizedimage, f"Control_Switch_RH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    if Control_Switch_RH_Status!="":
                                        if len(Control_Switch_RH_Status_Coordainate_List)!=0:
                                            xmin,ymin,xmax,ymax=Control_Switch_RH_Status_Coordainate_List[0][0],Control_Switch_RH_Status_Coordainate_List[0][1],Control_Switch_RH_Status_Coordainate_List[0][2],Control_Switch_RH_Status_Coordainate_List[0][3]
                                        else:
                                            xmin,ymin,xmax,ymax=1394,802,1816,1106
                                        color=(0,0,255)
                                        cv2.putText(resizedimage, f"Control_Switch_RH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        Control_Switch_RH="NOTOK"
                                        cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                                    else:
                                        Control_Switch_RH="MISSING" 

                            
                            if  images == "CAM7.jpg":               
                                resizedimage,color_varient,varient,Rear_Indicator_RH_Status,Rear_Panel_Status,Rear_Indicator_LH_Status,Instrument_Cluster_Status,Control_Switch_Status,Front_Indicator_LH_Status,Driver_motor_Status,Glove_Box_RH_Status,Neck_Piece_Status,Front_Indicator_RH_Status,Grab_Handle_Status,Head_Lamp_Status,detectcolor,detectcolor_front_color,Control_Switch_RH_Status,Control_Switch_LH_Status,reardecal_Status,frontdecal_Status,Rear_Indicator_LH_Status_Coordainate_List,Rear_Indicator_RH_Status_Coordainate_List,Rear_Panel_Status_Coordainate_List,Instrument_Cluster_Status_Coordinate_List,Control_Switch_RH_Status_Coordainate_List,Control_Switch_LH_Status_Coordainate_List,Front_Indicator_LH_Status_Coodainate_List,Front_Indicator_LH_Status_Coodainate_List,Glove_Box_RH_Coordinate_List,Driver_motor_Status_Coordinate_List,Neck_Piece_Status_Coordinate_List,Front_Indicator_RH_Status_Coordiante_List,frontdecal_Status_Coordinate_List,reardecal_Status_Coordinate_List,Grab_Handle_Status_Coordinate_List,Hand_Lamp_Statsu_Coordiante_List,SIDE_RAIL_LH_Status,SIDE_RAIL_RH_Status,SIDE_RAIL_LH_Status_LIST,SIDE_RAIL_RH_Status_LIST,Rear_Indicator_LH_Variant,Rear_Indicator_RH_Variant,Rear_Panel_Variant,Rear_Decal_Variant,Side_Rail_RH_Color,Side_Rail_LH_Color=inference(parameterobj,model_CROP,class_names_CROP,images,color_Code,variant)
                                if passcamera7 == False:
                                    Head_Lamp=Head_Lamp_Status
                                    Driver_motor=Driver_motor_Status
                                    detectcolor=detectcolor
                                colorverify=color_verfication(detectcolor,color_Code)

                               
                                if Head_Lamp=="OK" and len(Hand_Lamp_Statsu_Coordiante_List) != 0:
                                    xmin,ymin,xmax,ymax=Hand_Lamp_Statsu_Coordiante_List[0][0],Hand_Lamp_Statsu_Coordiante_List[0][1],Hand_Lamp_Statsu_Coordiante_List[0][2],Hand_Lamp_Statsu_Coordiante_List[0][3]
                                    Head_Lamp="OK"
                                    if colorverify==True:
                                        Head_Lamp="OK"
                                        color = (0, 255, 0)
                                        cv2.putText(resizedimage, f"Head_Lamp OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                    elif Head_Lamp == "OK" and colorverify == False:
                                        Head_Lamp="MISSING"
                                        cv2.putText(resizedimage, "ABSENT_Head_Lamp", (150, 153 - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)
                                    else:
                                        color = (0, 0, 255)
                                        cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                        if passcamera4 == False:
                                            Head_Lamp="NOTOK"
                                        cv2.putText(resizedimage, f"Head_Lamp NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                elif Head_Lamp == "NOTOK" and len(Hand_Lamp_Statsu_Coordiante_List) != 0:
                                    Head_Lamp="NOTOK"
                                    xmin,ymin,xmax,ymax=Hand_Lamp_Statsu_Coordiante_List[0][0],Hand_Lamp_Statsu_Coordiante_List[0][1],Hand_Lamp_Statsu_Coordiante_List[0][2],Hand_Lamp_Statsu_Coordiante_List[0][3]
                                    color = (0, 0, 255)
                                    cv2.putText(resizedimage, f"Head_Lamp NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    Head_Lamp="MISSING"
                                    cv2.putText(resizedimage, "ABSENT_Head_Lamp", (150, 153 - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)    
                                            
                                if Driver_motor == "OK" and len(Driver_motor_Status_Coordinate_List) != 0:
                                    xmin,ymin,xmax,ymax=Driver_motor_Status_Coordinate_List[0][0],Driver_motor_Status_Coordinate_List[0][1],Driver_motor_Status_Coordinate_List[0][2],Driver_motor_Status_Coordinate_List[0][3]
                                    Driver_motor="OK"
                                    color = (0, 255, 0)
                                    cv2.putText(resizedimage, f"Driver_motor_cover OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle(resizedimage, (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    Head_Lamp="MISSING"
                                    cv2.putText(resizedimage, "ABSENT_Driver_motor_cover", (150, 200 - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)
                                    Driver_motor="MISSING"
                                
                                if Head_Lamp == "OK" and Driver_motor == "OK":
                                    passcamera4 = True
                                    
                                cv2.imwrite(os.path.join(NOTOK_kitnumberfolder,images),resizedimage)
                            

                            if images =="CAM8.jpg":
                                resizedimage,color_varient,varient,Rear_Indicator_RH_Status,Rear_Panel_Status,Rear_Indicator_LH_Status,Instrument_Cluster_Status,Control_Switch_Status,Front_Indicator_LH_Status,Driver_motor_Status,Glove_Box_RH_Status,Neck_Piece_Status,Front_Indicator_RH_Status,Grab_Handle_Status,Head_Lamp_Status,detectcolor,detectcolor_front_color,Control_Switch_RH_Status,Control_Switch_LH_Status,reardecal_Status,frontdecal_Status,Rear_Indicator_LH_Status_Coordainate_List,Rear_Indicator_RH_Status_Coordainate_List,Rear_Panel_Status_Coordainate_List,Instrument_Cluster_Status_Coordinate_List,Control_Switch_RH_Status_Coordainate_List,Control_Switch_LH_Status_Coordainate_List,Front_Indicator_LH_Status_Coodainate_List,Front_Indicator_LH_Status_Coodainate_List,Glove_Box_RH_Coordinate_List,Driver_motor_Status_Coordinate_List,Neck_Piece_Status_Coordinate_List,Front_Indicator_RH_Status_Coordiante_List,frontdecal_Status_Coordinate_List,reardecal_Status_Coordinate_List,Grab_Handle_Status_Coordinate_List,Hand_Lamp_Statsu_Coordiante_List,SIDE_RAIL_LH_Status,SIDE_RAIL_RH_Status,SIDE_RAIL_LH_Status_LIST,SIDE_RAIL_RH_Status_LIST,Rear_Indicator_LH_Variant,Rear_Indicator_RH_Variant,Rear_Panel_Variant,Rear_Decal_Variant,Side_Rail_RH_Color,Side_Rail_LH_Color=inference(parameterobj,model_6,class_names_6,images,color_Code,variant)
                                #resizedimage=cv2.imread(os.path.join(parameterobj.Raw_Images_path,images))
                                #cv2.imwrite(os.path.join(kitnumberfolder,images),resizedimage)
                                CAM8_STATUS="OK"
                                cam8data=resizedimage
                                
                            if images == "CAM4.jpg":
                                resizedimage = cv2.resize(resizedimage,(2448,2048))
                            cv2.imwrite(os.path.join(kitnumberfolder,images),resizedimage)
                            try:    
                                originalimage = cv2.imread(os.path.join(parameterobj.Raw_Images_path, images))  # Read the image
                                if originalimage is not None:  # Check if the image is valid
                                    cv2.imwrite(os.path.join(Backup_kitnumberfolder, images), originalimage)  # Save the image
                                else:
                                    print(f"Image '{images}' is empty or invalid.")
                            except Exception as e:
                                traceback.print_exc()
                                print(traceback.print_exc())
                            os.remove(os.path.join(parameterobj.Raw_Images_path,images))
                        

                        if Grab_Handle=="MISSING" or Grab_Handle=='':
                            Grab_Handle=CAM3Grab_Handle

                        # if Glove_Box_RH=="NOTOK" and  Glove_Box_LH =="OK":
                        #     Glove_Box_LH="NOTOK"
                        #     xmin,ymin,xmax,ymax=900,540,1650,1389
                        #     color = (0, 0, 255)
                        #     images="CAM4.jpg"
                        #     cv2.rectangle(glove_box_lh_data, (xmin, ymin), (xmax, ymax),color , 2)
                        #     cv2.putText(glove_box_lh_data, f"Glove_Box_LH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        #     cv2.imwrite(os.path.join(kitnumberfolder,images),glove_box_lh_data)
                        
                        # if Glove_Box_RH=="MISSING":
                        #     if Glove_Box_LH=="OK":
                        #         color = (0, 255, 0)
                        #         images="CAM4.jpg"
                        #         xmin,ymin,xmax,ymax=900,540,1650,1389
                        #         cv2.rectangle(glove_box_lh_data, (xmin, ymin), (xmax, ymax),color , 2)
                        #         cv2.putText(glove_box_lh_data, f"Glove_Box_LH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        #         cv2.imwrite(os.path.join(kitnumberfolder,images),glove_box_lh_data)
                        # if Glove_Box_LH=="OK":
                        #         color = (0, 255, 0)
                        #         images="CAM4.jpg"
                        #         xmin,ymin,xmax,ymax=900,540,1650,1389
                        #         cv2.rectangle(glove_box_lh_data, (xmin, ymin), (xmax, ymax),color , 2)
                        #         cv2.putText(glove_box_lh_data, f"Glove_Box_LH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        #         cv2.imwrite(os.path.join(kitnumberfolder,images),glove_box_lh_data)
                        
                        if cam1_reardecal_Status_current!="Present":
                            reardecal_Status_current=cam2reardecal_Status_current
                            Current_reardecal_Status_Coordinate_List = cam2_Current_reardecal_Status_Coordinate_List
                            Current_Rear_Decal_Variant = Cam2_Current_Rear_Decal_Variant
                            
                        # save current kit data on current json dict
                        current_json_data.update({ "Kitnumber": kitnumber, "Variant": varient, "Color": color_varient, "Rear_Indicator_LH": Rear_Indicator_LH_Status_current, "Rear_Indicator_LH_variant": Current_Rear_Indicator_LH_Variant, "Rear_Indicator_RH_variant": Current_Rear_Indicator_RH_Variant, "Rear_Panel_variant": Current_Rear_Panel_Variant, "Rear_Decal_variant": Current_Rear_Decal_Variant, "cam1color": cam1color, "cam2color": cam2color, "Rear_Indicator_RH": Rear_Indicator_RH_Status_Current, "Rear_Panel": Rear_Panel_Status_current, "Rear_Decal": reardecal_Status_current, "Instrment_cluster": Instrument_Cluster, "Control_switch_lh": Control_Switch_LH, "Control_switch_rh": Control_Switch_RH, "Front_indicator_lh": Front_Indicator_LH, "SIDE_RAIL_LH": SIDE_RAIL_LH, "Driver_motor": Driver_motor, "Glove_Box_RH": Glove_Box_RH, "Neck_Piece": Neck_Piece, "Front_indicator_rh": Front_Indicator_RH, "Front_decal": frontdecal, "Grab_handle": Grab_Handle, "SIDE_RAIL_RH": SIDE_RAIL_RH, "Head_Lamp": Head_Lamp, "Cam1_data": cam1data, "Cam2_data": cam2data, "Cam8_data": cam8data,"Rear_Indicator_Rh_Co":Current_Rear_Indicator_RH_Status_Coordainate_List,"Rear_Indicator_Lh_Co":Current_Rear_Indicator_LH_Status_Coordainate_List,"Rear_Panel_Co":Current_Rear_Panel_Status_Coordainate_List,"Rear_Decal_Co":Current_reardecal_Status_Coordinate_List,"kitfolder_path":kitnumberfolder })    
                
                    if previous_json_data["Kitnumber"]==None or previous_json_data["Kitnumber"]=="":
                        previous_json_data = current_json_data.copy()
                        current_json_data.update({ "Kitnumber": None, "Variant": None, "Color": None, "Rear_Indicator_LH": None, "Rear_Indicator_LH_variant": None, "Rear_Indicator_RH_variant": None, "Rear_Panel_variant": None, "Rear_Decal_variant": None, "cam1color": None, "cam2color": None, "Rear_Indicator_RH": None, "Rear_Panel": None, "Rear_Decal": None, "Instrment_cluster": None, "Control_switch_lh": None, "Control_switch_rh": None, "Front_indicator_lh": None, "SIDE_RAIL_LH": None, "Driver_motor": None, "Glove_Box_RH": None, "Neck_Piece": None, "Front_indicator_rh": None, "Front_decal": None, "Grab_handle": None, "SIDE_RAIL_RH": None, "Head_Lamp": None, "Cam1_data": None, "Cam2_data": None, "Cam8_data": None,"Rear_Indicator_Rh_Co":None,"Rear_Indicator_Lh_Co":None,"Rear_Panel_Co":None,"Rear_Decal_Co":None,"kitfolder_path":None,"kitfolder_path":None })    
                    else:
                        kitnumber=previous_json_data["Kitnumber"]
                        varient=previous_json_data["Variant"]
                        color_varient=previous_json_data["Color"]
                        Instrument_Cluster=previous_json_data["Instrment_cluster"]
                        Grab_Handle=previous_json_data["Grab_handle"]
                        Front_Indicator_LH=previous_json_data["Front_indicator_lh"]
                        Front_Indicator_RH=previous_json_data["Front_indicator_rh"]
                        Head_Lamp=previous_json_data["Head_Lamp"]
                        Neck_Piece=previous_json_data["Neck_Piece"]
                        Driver_motor=previous_json_data["Driver_motor"]
                        # Glove_Box_LH=previous_json_data["Glove_Box_LH"]
                        Glove_Box_RH=previous_json_data["Glove_Box_RH"]
                        kitnumberfolder=previous_json_data["kitfolder_path"]
                        Control_Switch_RH=previous_json_data["Control_switch_rh"]
                        Control_Switch_LH=previous_json_data["Control_switch_lh"]
                        frontdecal=previous_json_data["Front_decal"]
                        SIDE_RAIL_RH=previous_json_data["SIDE_RAIL_RH"]
                        SIDE_RAIL_LH=previous_json_data["SIDE_RAIL_LH"]
                        
                        if current_json_data["Rear_Indicator_LH"]=="Present":
                            Rear_Indicator_Lh_Co=current_json_data["Rear_Indicator_Lh_Co"]
                            xmin,ymin,xmax,ymax=Rear_Indicator_Lh_Co[0][0],Rear_Indicator_Lh_Co[0][1],Rear_Indicator_Lh_Co[0][2],Rear_Indicator_Lh_Co[0][3]
                            if current_json_data["Rear_Indicator_LH_variant"]==previous_json_data["Variant"]:
                                if current_json_data["cam1color"]==previous_json_data["Color"]:
                                    Rear_Indicator_LH="OK"
                                    color = (0, 255, 0)
                                    cv2.putText( current_json_data["Cam1_data"], f"Rear_Indicator_LH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle( current_json_data["Cam1_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    color = (0, 0, 255)
                                    cv2.rectangle(current_json_data["Cam1_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                    cv2.putText(current_json_data["Cam1_data"], f"Rear_Indicator_LH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    Rear_Indicator_LH="NOTOK"
                            else:
                                Rear_Indicator_LH="NOTOK"
                                color = (0, 0, 255)
                                cv2.rectangle(current_json_data["Cam1_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                cv2.putText(current_json_data["Cam1_data"], f"Rear_Indicator_LH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                               
                        else:
                            Rear_Indicator_LH="MISSING"


                        if current_json_data["Rear_Panel"]=="Present":
                            Rear_Panel_Co=current_json_data["Rear_Panel_Co"]
                            xmin,ymin,xmax,ymax=Rear_Panel_Co[0][0],Rear_Panel_Co[0][1],Rear_Panel_Co[0][2],Rear_Panel_Co[0][3]
                            if current_json_data["Rear_Panel_variant"]==previous_json_data["Variant"]:
                                if current_json_data["cam1color"]==previous_json_data["Color"]:
                                    Rear_Panel="OK"
                                    color = (0, 255, 0)
                                    cv2.putText( current_json_data["Cam1_data"], f"Rear_Panel OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle( current_json_data["Cam1_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    Rear_Panel="NOTOK"
                                    color = (0, 0, 255)
                                    cv2.rectangle( current_json_data["Cam1_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                    cv2.putText( current_json_data["Cam1_data"], f"Rear_Panel NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    
                            else:
                                Rear_Panel="NOTOK"
                                color = (0, 0, 255)
                                cv2.rectangle( current_json_data["Cam1_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                cv2.putText( current_json_data["Cam1_data"], f"Rear_Panel NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                        else:
                            Rear_Panel="MISSING"

                        
                        if current_json_data["Rear_Decal"]=="Present":
                            Rear_Decal_Co=current_json_data["Rear_Decal_Co"]
                            if len(Rear_Decal_Co)!=0:
                                xmin,ymin,xmax,ymax=Rear_Decal_Co[0][0],Rear_Decal_Co[0][1],Rear_Decal_Co[0][2],Rear_Decal_Co[0][3]
                            else:
                                xmin,ymin,xmax,ymax=1455,1218,1641,1323
                            print(f"1 :::::: {current_json_data['Rear_Decal_variant']}")
                            print(f"1 :::::: {previous_json_data['Variant']}")
                            # if current_json_data["Rear_Decal_variant"]==previous_json_data["Variant"]:
                                
                            if current_json_data["cam1color"]==previous_json_data["Color"]:
                                Reardecal="OK"
                                color = (0, 255, 0)
                                cv2.putText( current_json_data["Cam1_data"], f"Rear_Decal OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                cv2.rectangle( current_json_data["Cam1_data"], (xmin, ymin), (xmax, ymax),color , 2)
                            else:
                                Reardecal="NOTOK"
                                color = (0, 0, 255)
                                cv2.rectangle( current_json_data["Cam1_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                cv2.putText( current_json_data["Cam1_data"], f"Rear_Decal NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    
                            # else:
                            #     if len(Rear_Decal_Co)!=0:
                            #         xmin,ymin,xmax,ymax=Rear_Decal_Co[0][0],Rear_Decal_Co[0][1],Rear_Decal_Co[0][2],Rear_Decal_Co[0][3]
                            #     else:
                            #         xmin,ymin,xmax,ymax=1455,1218,1641,1323
                            #     Reardecal="NOTOK"
                            #     color = (0, 0, 255)
                            #     cv2.rectangle( current_json_data["Cam1_data"], (xmin, ymin), (xmax, ymax),color , 2)
                            #     cv2.putText( current_json_data["Cam1_data"], f"Rear_Decal NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)               
                        else:
                            Reardecal="MISSING"
                        
                        if current_json_data["Rear_Indicator_RH"]=="Present":
                            Rear_Indicator_Rh_Co=current_json_data["Rear_Indicator_Rh_Co"]
                            xmin,ymin,xmax,ymax=Rear_Indicator_Rh_Co[0][0],Rear_Indicator_Rh_Co[0][1],Rear_Indicator_Rh_Co[0][2],Rear_Indicator_Rh_Co[0][3]
                            # if current_json_data["Rear_Indicator_RH_variant"]==previous_json_data["Variant"] or current_json_data["Rear_Indicator_LH_variant"]==previous_json_data["Variant"]:
                            #     if current_json_data["cam2color"]==previous_json_data["Color"] or current_json_data["cam1color"]==previous_json_data["Color"]:
                            if current_json_data["Rear_Indicator_RH_variant"]==previous_json_data["Variant"] or current_json_data["Rear_Indicator_LH_variant"]==previous_json_data["Variant"]:
                                if current_json_data["cam2color"]==previous_json_data["Color"] or current_json_data["cam1color"]==previous_json_data["Color"]:
                                    Rear_Indicator_RH="OK"
                                    color = (0, 255, 0)
                                    cv2.putText(current_json_data["Cam2_data"], f"Rear_Indicator_RH OK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    cv2.rectangle(current_json_data["Cam2_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                else:
                                    Rear_Indicator_RH="NOTOK"
                                    color = (0, 0, 255)
                                    cv2.rectangle(current_json_data["Cam2_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                    cv2.putText(current_json_data["Cam2_data"], f"Rear_Indicator_RH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                    
                            else:
                                Rear_Indicator_RH="NOTOK"
                                color = (0, 0, 255)
                                cv2.rectangle(current_json_data["Cam2_data"], (xmin, ymin), (xmax, ymax),color , 2)
                                cv2.putText(current_json_data["Cam2_data"], f"Rear_Indicator_RH NOTOK", (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 2)
                                
                        else:
                            Rear_Indicator_RH="MISSING"

                        if current_json_data["Cam2_data"] is not None and current_json_data["Cam2_data"].size > 0:
                            cv2.imwrite(os.path.join(kitnumberfolder, "CAM2.jpg"), current_json_data["Cam2_data"])

                        if current_json_data["Cam1_data"] is not None and current_json_data["Cam1_data"].size > 0:
                            cv2.imwrite(os.path.join(kitnumberfolder, "CAM1.jpg"), current_json_data["Cam1_data"])

                        if current_json_data["Cam8_data"] is not None and current_json_data["Cam8_data"].size > 0:
                            cv2.imwrite(os.path.join(kitnumberfolder, "CAM8.jpg"), current_json_data["Cam8_data"])

                        
                        if variant == None:
                            temp_variant = "pro_3001"
                        # raw data save
                        elif variant == "pro":
                            temp_variant = "pro_3001"
                        elif variant == "premium":
                            temp_variant = "premium_3501"
                        elif variant == "urban":
                            if "3502" in vairant_list and Instrument_Cluster == "OK":
                                temp_variant = "urban_3502"
                            elif "3502" in vairant_list and Instrument_Cluster == "NOTOK":
                                temp_variant = "urban_3502"
                            elif "3503" in vairant_list and Instrument_Cluster == "OK":
                                temp_variant = "urban_3503"
                            elif "3503" in vairant_list and Instrument_Cluster == "NOTOK":
                                temp_variant = "urban_3503"
                            else:
                                temp_variant = "urban_3503"
                            

                        RAW=parameterobj.Insert_CONNECTION_RAW_DATA(kitnumber,temp_variant,color_varient,Instrument_Cluster,Control_Switch,Grab_Handle,Front_Indicator_LH,Front_Indicator_RH,Rear_Indicator_LH,Rear_Indicator_RH,Rear_Panel,Head_Lamp,Neck_Piece,Driver_motor,Glove_Box_RH,kitnumberfolder,Control_Switch_RH,Control_Switch_LH,frontdecal,Reardecal,SIDE_RAIL_RH,SIDE_RAIL_LH)

                        Bypass_Part=parameterobj.fetch_Bypass_Part(temp_variant,color_varient)
                        if Bypass_Part:  
                            Instrument_Cluster_Bypass=str(Bypass_Part["Instrument_Cluster"])
                            try:
                                Control_Switch_RH_Bypass=str(Bypass_Part["Control_Switch_RH"])
                                Control_Switch_LH_Bypass=str(Bypass_Part["Control_Switch_LH"])
                            except Exception as E:
                                Control_Switch_RH_Bypass=str(Bypass_Part["Control_Switch"])
                                Control_Switch_LH_Bypass=str(Bypass_Part["Control_Switch"])
                            
                            Front_Indicator_LH_Bypass=str(Bypass_Part["Front_Indicator_LH"])
                            Rear_Indicator_LH_Bypass=str(Bypass_Part["Rear_Indicator_LH"])
                            Rear_Indicator_RH_Bypass=str(Bypass_Part["Rear_Indicator_RH"])
                            Rear_Panel_Bypass=str(Bypass_Part["Rear_Panel"])
                            # Glove_Box_LH_Bypass=str(Bypass_Part["Glove_Box_LH"])
                            Driver_motor_Bypass=str(Bypass_Part["Driver_motor"])
                            Glove_Box_RH_Bypass=str(Bypass_Part["Glove_Box_RH"])
                            Neck_Piece_Bypass=str(Bypass_Part["Neck_Piece"])
                            Front_Indicator_RH_Bypass=str(Bypass_Part["Front_Indicator_RH"])
                            Head_Lamp_Bypass=str(Bypass_Part["Head_Lamp"])
                            Grab_Handle_Bypass=str(Bypass_Part["Grab_Handle"])
                            Front_decal_Bypass=str(Bypass_Part["Front_Decal"])
                            Rear_decal_Bypasss=str(Bypass_Part["Rear_Decal"])
                            SIDE_RAIL_LH_Bypass=str(Bypass_Part["SIDE_RAIL_LH"])
                            SIDE_RAIL_RH_Bypass=str(Bypass_Part["SIDE_RAIL_RH"])
                            
                            if SIDE_RAIL_LH_Bypass=="1":
                                SIDE_RAIL_LH="BYPASS"

                            if SIDE_RAIL_RH_Bypass=="1":
                                SIDE_RAIL_RH="BYPASS"

                            if Instrument_Cluster_Bypass=="1":
                                Instrument_Cluster="BYPASS"
                            
                            if Front_decal_Bypass=="1":
                                frontdecal="BYPASS"
                            if Rear_decal_Bypasss=="1":
                                Reardecal="BYPASS"
                            
                            if Control_Switch_RH_Bypass=="1":
                                Control_Switch_RH="BYPASS"
                            

                            if Control_Switch_LH_Bypass=="1":
                                Control_Switch_LH="BYPASS"
                            
                            if Front_Indicator_LH_Bypass=="1":
                                Front_Indicator_LH="BYPASS"
                            
                            if Rear_Indicator_LH_Bypass=="1":
                                Rear_Indicator_LH="BYPASS"
                            
                            if Rear_Indicator_RH_Bypass=="1":
                                Rear_Indicator_RH="BYPASS"
                            
                            if Rear_Panel_Bypass=="1":
                                Rear_Panel="BYPASS"

                            # if Glove_Box_LH_Bypass=="1":
                            #     Glove_Box_LH="BYPASS"
                            
                            if Glove_Box_RH_Bypass=="1":
                                Glove_Box_RH="BYPASS"
                            
                            if Neck_Piece_Bypass=="1":
                                Neck_Piece="BYPASS"

                            if Driver_motor_Bypass=="1":
                                Driver_motor="BYPASS"

                            if Front_Indicator_RH_Bypass=="1":
                                Front_Indicator_RH="BYPASS"
                            
                            if Head_Lamp_Bypass=="1":
                                Head_Lamp="BYPASS"

                            if Grab_Handle_Bypass=="1":
                                Grab_Handle="BYPASS"

                            if (Rear_Indicator_LH in ["OK","BYPASS"] and Rear_Panel in ["OK","BYPASS"]) :
                                    CAM1_STATUS="OK"
                            else:
                                if (Rear_Indicator_LH in ["MISSING"] or Rear_Panel in ["MISSING"]):
                                    CAM1_STATUS="MISSING"
                                if (Rear_Indicator_LH in ["NOTOK"] or Rear_Panel in ["NOTOK"]):
                                    CAM1_STATUS="NOTOK"
                                
                            if(Rear_Indicator_RH in ["OK","BYPASS"] and Reardecal in ["OK","BYPASS"]):
                                    CAM2_STATUS="OK"
                            else:
                                if (Rear_Indicator_RH in ["MISSING"] or Reardecal in ["MISSING"]):
                                    CAM2_STATUS="MISSING"
                                if (Rear_Indicator_RH in ["NOTOK"] or Reardecal in ["NOTOK"]):
                                    CAM2_STATUS="NOTOK"
                                
                            if ( Front_Indicator_LH in ["OK","BYPASS"] and SIDE_RAIL_LH in ["OK","BYPASS"] and Grab_Handle in ["OK","BYPASS"]):
                                CAM3_STATUS="OK"
                            else:
                                if ( Front_Indicator_LH in ["MISSING"] or SIDE_RAIL_LH in ["MISSING"] or Grab_Handle in ["MISSING"]) :
                                    CAM3_STATUS="MISSING"
                                if ( Front_Indicator_LH in ["NOTOK"] or SIDE_RAIL_LH in ["NOTOK"] or Grab_Handle in ["NOTOK"]) :
                                    CAM3_STATUS="NOTOK"

                            if Head_Lamp in ["OK","BYPASS"] and Driver_motor in ["OK","BYPASS"] :
                                CAM4_STATUS="OK"
                            else:
                                if Head_Lamp in ["MISSING"] or Driver_motor in ["MISSING"] :
                                    CAM4_STATUS="MISSING"
                                if (Head_Lamp in ["NOTOK"]) :
                                    CAM4_STATUS="NOTOK"

                            if Glove_Box_RH in ["OK","BYPASS"]:
                                CAM5_STATUS="OK"
                                
                            else:
                                if Glove_Box_RH in ["MISSING"]:
                                    CAM5_STATUS="MISSING"
                                    
                                if Glove_Box_RH in ["NOTOK"]:
                                    CAM5_STATUS="NOTOK"
                            

                            if (Instrument_Cluster in ["OK","BYPASS"] and Control_Switch_RH in ["OK","BYPASS"] and Control_Switch_LH in ["OK","BYPASS"]) and (Neck_Piece in ["OK","BYPASS"] and Front_Indicator_RH in ["OK","BYPASS"]) and SIDE_RAIL_RH in ["OK","BYPASS"]  and frontdecal in ["OK","BYPASS"]:
                                CAM6_STATUS="OK"
                            else:
                                if (Instrument_Cluster in ["MISSING"] or Control_Switch_RH in ["MISSING"] or Control_Switch_LH in ["MISSING"] or Neck_Piece in ["MISSING"] or Front_Indicator_RH in ["MISSING"] ) or SIDE_RAIL_RH in ["MISSING"]  or frontdecal in ["MISSING"]:
                                    CAM6_STATUS="MISSING"
                                if (Instrument_Cluster in ["NOTOK"] or Control_Switch_RH in ["NOTOK"] or Control_Switch_LH in ["NOTOK"] or Neck_Piece in ["NOTOK"] or Front_Indicator_RH in ["NOTOK"] ) or SIDE_RAIL_RH in ["NOTOK"]  or frontdecal in ["NOTOK"]:
                                    CAM6_STATUS="NOTOK"

                            if Head_Lamp in ["OK","BYPASS"] and Driver_motor in ["OK","BYPASS"]:
                                CAM7_STATUS="OK"
                            else:
                                if Head_Lamp in ["MISSING"] or Driver_motor in ["MISSING"]:
                                    CAM7_STATUS="MISSING"
                                if Head_Lamp in ["NOTOK"] :
                                    CAM7_STATUS="NOTOK"

                        if color_varient in ["hazlewood","hazelwood"]:
                            color_varient="hazelnut"
                        # insert object status on tabel
                        FINALSTATUS=parameterobj.Insert_CONNECTION(kitnumber,temp_variant,color_varient,CAM1_STATUS,CAM2_STATUS,CAM3_STATUS,CAM4_STATUS,CAM5_STATUS,CAM6_STATUS,CAM7_STATUS,CAM8_STATUS,Instrument_Cluster,Control_Switch,Grab_Handle,Front_Indicator_LH,Front_Indicator_RH,Rear_Indicator_LH,Rear_Indicator_RH,Rear_Panel,Head_Lamp,Neck_Piece,Driver_motor,Glove_Box_RH,kitnumberfolder,Control_Switch_RH,Control_Switch_LH,frontdecal,Reardecal,SIDE_RAIL_RH,SIDE_RAIL_LH)
                        # current json data copy in previous json data
                        
                        previous_json_data = current_json_data.copy()
                        # empty current json data
                        current_json_data.update({ "Kitnumber": None, "Variant": None, "Color": None, "Rear_Indicator_LH": None, "Rear_Indicator_LH_variant": None, "Rear_Indicator_RH_variant": None, "Rear_Panel_variant": None, "Rear_Decal_variant": None, "cam1color": None, "cam2color": None, "Rear_Indicator_RH": None, "Rear_Panel": None, "Rear_Decal": None, "Instrment_cluster": None, "Control_switch_lh": None, "Control_switch_rh": None, "Front_indicator_lh": None, "SIDE_RAIL_LH": None, "Driver_motor": None, "Glove_Box_RH": None, "Neck_Piece": None, "Front_indicator_rh": None, "Front_decal": None, "Grab_handle": None, "SIDE_RAIL_RH": None, "Head_Lamp": None, "Cam1_data": None, "Cam2_data": None, "Cam8_data": None,"Rear_Indicator_Rh_Co":None,"Rear_Indicator_Lh_Co":None,"Rear_Panel_Co":None,"Rear_Decal_Co":None ,"kitfolder_path":None})    
                        try:
                            # sent socket trigger to UI
                            KIOSK.kios_socket_sent()
                            print("KISOS SENT :- FETCH-KIOSK")
                            logging.info(f"SOCKET Sent :FETCH-KIOSK")
                            # Exetned_socket.Extend_socket_sent()
                            # logging.info("Extends SENT :- FETCH-OCR")
                        except Exception as e:
                            print(e)
                            logging.error(f"Error : SOCKET Sent eroor :{traceback.print_exc()}")
                        # parameterobj.Insert_OCR_Table(kitnumber)
                        
                        try:
                            if FINALSTATUS=="OK":
                                filename=f"{parameterobj.ALARM_STATUS}OK.txt"
                                fd = open(filename,"a")
                                fd.close()
                            else:
                                filename=f"{parameterobj.ALARM_STATUS}NOTOK.txt"
                                fd = open(filename,"a")
                                fd.close()
                            
                        except Exception as e:
                            print(e)
                            logging.error(f"Error : ALARAM File create error :{e}")
                        endtimetime=int(time.time()*1000)
                        print(endtimetime-starttime)
            except Exception as e:
                parameterobj.logs_entry("ERROR","Critical","ALGORITHM","VISION: Main Function")
                print(f" while loop error {traceback.print_exc()}")

    except Exception as e:
        traceback.print_exc()
        print(f"Error in main: {images}{traceback.print_exc()}")
        logging.error(f"Error : main function :{traceback.print_exc()}")
        parameterobj.logs_entry("ERROR","Critical","ALGORITHM","VISION: Main Function")

if __name__ == "__main__":
    main()
