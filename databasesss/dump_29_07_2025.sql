-- MySQL dump 10.13  Distrib 8.0.36, for Linux (x86_64)
--
-- Host: localhost    Database: chetak_db
-- ------------------------------------------------------
-- Server version	8.0.42-0ubuntu0.22.04.1

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `Vision_last_Record`
--

DROP TABLE IF EXISTS `Vision_last_Record`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Vision_last_Record` (
  `id` int NOT NULL AUTO_INCREMENT,
  `Rear_Indicator_LH` varchar(45) DEFAULT NULL,
  `Rear_Indicator_RH` varchar(45) DEFAULT NULL,
  `Rear_Panel` varchar(45) DEFAULT NULL,
  `Rear_Decal` varchar(45) DEFAULT NULL,
  `Color` varchar(45) DEFAULT NULL,
  `Variant` varchar(45) DEFAULT NULL,
  `Path` varchar(405) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=72 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `automation_stats`
--

DROP TABLE IF EXISTS `automation_stats`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `automation_stats` (
  `id` int NOT NULL AUTO_INCREMENT,
  `bal_plc` varchar(45) DEFAULT NULL,
  `plc` varchar(45) DEFAULT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datettime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10835 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `bypass_mode`
--

DROP TABLE IF EXISTS `bypass_mode`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `bypass_mode` (
  `id` int NOT NULL AUTO_INCREMENT,
  `kit_bypass` varchar(45) DEFAULT '0',
  `vision_system_bypass` varchar(45) DEFAULT '0',
  `employee_id` varchar(45) NOT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datettime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=46 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `camera_stats`
--

DROP TABLE IF EXISTS `camera_stats`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `camera_stats` (
  `id` int NOT NULL AUTO_INCREMENT,
  `camera_1` varchar(45) DEFAULT NULL,
  `camera_2` varchar(45) DEFAULT NULL,
  `camera_3` varchar(45) DEFAULT NULL,
  `camera_4` varchar(45) DEFAULT NULL,
  `camera_5` varchar(45) DEFAULT NULL,
  `camera_6` varchar(45) DEFAULT NULL,
  `camera_7` varchar(45) DEFAULT NULL,
  `camera_8` varchar(45) DEFAULT NULL,
  `camera_9` varchar(45) DEFAULT NULL,
  `camera_10` varchar(45) DEFAULT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datettime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6987 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `error_logs`
--

DROP TABLE IF EXISTS `error_logs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `error_logs` (
  `id` int NOT NULL AUTO_INCREMENT,
  `error_message` text NOT NULL,
  `severity` varchar(50) DEFAULT NULL,
  `source_table_name` varchar(255) DEFAULT NULL,
  `team` varchar(50) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=137767 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `login`
--

DROP TABLE IF EXISTS `login`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `login` (
  `Login_id` int NOT NULL AUTO_INCREMENT,
  `Login_password` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`Login_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `machine_stats`
--

DROP TABLE IF EXISTS `machine_stats`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `machine_stats` (
  `id` int NOT NULL AUTO_INCREMENT,
  `cpu_usage` varchar(45) NOT NULL,
  `gpu_usage` varchar(45) NOT NULL,
  `cpu_temprature` varchar(45) NOT NULL,
  `gpu_temprature` varchar(45) NOT NULL,
  `ram_usage` varchar(45) NOT NULL,
  `storage_info` varchar(45) NOT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datettime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=47212 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `migrations`
--

DROP TABLE IF EXISTS `migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `migrations` (
  `id` int NOT NULL AUTO_INCREMENT,
  `timestamp` bigint NOT NULL,
  `name` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `ocr_results`
--

DROP TABLE IF EXISTS `ocr_results`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `ocr_results` (
  `id` int NOT NULL AUTO_INCREMENT,
  `camera_10` varchar(45) DEFAULT NULL,
  `kit_number` varchar(45) DEFAULT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datettime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=28047 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `plc_results`
--

DROP TABLE IF EXISTS `plc_results`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `plc_results` (
  `id` int NOT NULL AUTO_INCREMENT,
  `start_trigger` varchar(45) DEFAULT NULL,
  `light_trigger` varchar(45) DEFAULT NULL,
  `Created_Datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=55351 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `plc_tabel`
--

DROP TABLE IF EXISTS `plc_tabel`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `plc_tabel` (
  `Id` int NOT NULL AUTO_INCREMENT,
  `Start_Trigger` varchar(45) DEFAULT NULL,
  `Light_Trigger` varchar(45) DEFAULT NULL,
  `Created_Datetime` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  `Updated_Datetime` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `premium_3501_variant`
--

DROP TABLE IF EXISTS `premium_3501_variant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `premium_3501_variant` (
  `id` int DEFAULT NULL,
  `part` text,
  `isbypass` int DEFAULT NULL,
  `camera` text,
  `created_datetime` text,
  `updated_datetime` text,
  `color` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `premium_variant`
--

DROP TABLE IF EXISTS `premium_variant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `premium_variant` (
  `id` int NOT NULL AUTO_INCREMENT,
  `part` varchar(45) DEFAULT NULL,
  `isbypass` varchar(45) DEFAULT '0',
  `camera` varchar(45) DEFAULT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datetime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `color` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=91 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `pro_3001_variant`
--

DROP TABLE IF EXISTS `pro_3001_variant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pro_3001_variant` (
  `id` int DEFAULT NULL,
  `part` text,
  `isbypass` int DEFAULT NULL,
  `camera` text,
  `created_datetime` text,
  `updated_datetime` text,
  `color` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `pro_variant`
--

DROP TABLE IF EXISTS `pro_variant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pro_variant` (
  `id` int NOT NULL AUTO_INCREMENT,
  `part` varchar(105) DEFAULT NULL,
  `isbypass` varchar(45) DEFAULT '0',
  `camera` varchar(45) DEFAULT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datetime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `color` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=73 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `process`
--

DROP TABLE IF EXISTS `process`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `process` (
  `Id` int NOT NULL AUTO_INCREMENT,
  `Kit_Number` varchar(45) DEFAULT NULL,
  `Variant_Type` varchar(45) DEFAULT NULL,
  `Camera_1` varchar(45) DEFAULT NULL,
  `Camera_2` varchar(45) DEFAULT NULL,
  `Camera_3` varchar(45) DEFAULT NULL,
  `Camera_4` varchar(45) DEFAULT NULL,
  `Camera_5` varchar(45) DEFAULT NULL,
  `Camera_6` varchar(45) DEFAULT NULL,
  `Camera_7` varchar(45) DEFAULT NULL,
  `Camera_8` varchar(45) DEFAULT NULL,
  `Instrument_Cluster` varchar(45) DEFAULT NULL,
  `Control_switch` varchar(45) DEFAULT NULL,
  `Grab_Handle` varchar(45) DEFAULT NULL,
  `Front_Indicator_RH` varchar(45) DEFAULT NULL,
  `Head_Lamp` varchar(45) DEFAULT NULL,
  `Neck_Piece` varchar(45) DEFAULT NULL,
  `Rear_Panel` varchar(45) DEFAULT NULL,
  `Rear_Indicator_LH` varchar(45) DEFAULT NULL,
  `glovebox_RH` varchar(45) DEFAULT NULL,
  `Front_Indicator_LH` varchar(45) DEFAULT NULL,
  `glovebox_LH` varchar(45) DEFAULT NULL,
  `Rear_Indicator_RH` varchar(45) DEFAULT NULL,
  `Final_Status` varchar(45) DEFAULT NULL,
  `Final_Path` varchar(405) DEFAULT NULL,
  `Created_Datetime` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  `Updated_Datetime` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `system_parameters`
--

DROP TABLE IF EXISTS `system_parameters`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `system_parameters` (
  `ID` int NOT NULL AUTO_INCREMENT,
  `Camera_1` varchar(45) DEFAULT NULL,
  `Camera_2` varchar(45) DEFAULT NULL,
  `PLC` varchar(45) DEFAULT NULL,
  `BALPLC` varchar(45) DEFAULT NULL,
  `GPU_System` varchar(45) DEFAULT NULL,
  `CPU_System` varchar(45) DEFAULT NULL,
  `Created_Datetime` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  `Updated_Datettime` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (`ID`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `urban_3502_variant`
--

DROP TABLE IF EXISTS `urban_3502_variant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `urban_3502_variant` (
  `id` int DEFAULT NULL,
  `part` text,
  `isbypass` int DEFAULT NULL,
  `camera` text,
  `created_datetime` text,
  `updated_datetime` text,
  `color` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `urban_3503_variant`
--

DROP TABLE IF EXISTS `urban_3503_variant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `urban_3503_variant` (
  `id` int DEFAULT NULL,
  `part` text,
  `isbypass` int DEFAULT NULL,
  `camera` text,
  `created_datetime` text,
  `updated_datetime` text,
  `color` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `urban_variant`
--

DROP TABLE IF EXISTS `urban_variant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `urban_variant` (
  `id` int NOT NULL AUTO_INCREMENT,
  `part` varchar(105) DEFAULT NULL,
  `isbypass` varchar(45) DEFAULT '0',
  `camera` varchar(45) DEFAULT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datetime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `color` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=73 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `user_authentication`
--

DROP TABLE IF EXISTS `user_authentication`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user_authentication` (
  `login_id` varchar(45) NOT NULL,
  `login_password` varchar(45) DEFAULT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datettime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`login_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `variant`
--

DROP TABLE IF EXISTS `variant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `variant` (
  `ID` int NOT NULL AUTO_INCREMENT,
  `Variant_Type` varchar(45) DEFAULT NULL,
  `Part` varchar(105) DEFAULT NULL,
  `IsBypass` varchar(45) DEFAULT '0',
  `Camera` varchar(45) DEFAULT NULL,
  `Created_Datetime` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  `Updated_Datetime` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (`ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vision_results`
--

DROP TABLE IF EXISTS `vision_results`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vision_results` (
  `id` int NOT NULL AUTO_INCREMENT,
  `kit_number` varchar(45) DEFAULT NULL,
  `variant_type` varchar(45) DEFAULT NULL,
  `color` varchar(50) DEFAULT NULL,
  `camera_1` varchar(45) DEFAULT NULL,
  `camera_2` varchar(45) DEFAULT NULL,
  `camera_3` varchar(45) DEFAULT NULL,
  `camera_4` varchar(45) DEFAULT NULL,
  `camera_5` varchar(45) DEFAULT NULL,
  `camera_6` varchar(45) DEFAULT NULL,
  `camera_7` varchar(45) DEFAULT NULL,
  `camera_8` varchar(45) DEFAULT NULL,
  `Instrument_Cluster` varchar(45) DEFAULT NULL,
  `Control_Switch_LH` varchar(45) DEFAULT NULL,
  `Control_Switch_RH` varchar(45) DEFAULT NULL,
  `Grab_Handle` varchar(45) DEFAULT NULL,
  `Front_Indicator_LH` varchar(45) DEFAULT NULL,
  `Front_Indicator_RH` varchar(45) DEFAULT NULL,
  `Rear_Indicator_LH` varchar(45) DEFAULT NULL,
  `Rear_Indicator_RH` varchar(45) DEFAULT NULL,
  `Head_Lamp` varchar(45) DEFAULT NULL,
  `Neck_Piece` varchar(45) DEFAULT NULL,
  `Rear_Panel` varchar(45) DEFAULT NULL,
  `Drive_Motor_Cover` varchar(45) DEFAULT NULL,
  `Glove_Box` varchar(45) DEFAULT NULL,
  `Front_Decal` varchar(45) DEFAULT NULL,
  `Rear_Decal` varchar(45) DEFAULT NULL,
  `Side_Rail_LH` varchar(45) DEFAULT NULL,
  `Side_Rail_RH` varchar(45) DEFAULT NULL,
  `Final_Status` varchar(45) DEFAULT NULL,
  `Final_Path` varchar(405) DEFAULT NULL,
  `comment` varchar(105) DEFAULT NULL,
  `bypass` tinyint DEFAULT '0',
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datetime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=22396 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vision_results_RAW_DATA`
--

DROP TABLE IF EXISTS `vision_results_RAW_DATA`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vision_results_RAW_DATA` (
  `id` int NOT NULL AUTO_INCREMENT,
  `kit_number` varchar(45) DEFAULT NULL,
  `variant_type` varchar(45) DEFAULT NULL,
  `color` varchar(50) DEFAULT NULL,
  `Instrument_Cluster` varchar(45) DEFAULT NULL,
  `Control_Switch_LH` varchar(45) DEFAULT NULL,
  `Control_Switch_RH` varchar(45) DEFAULT NULL,
  `Grab_Handle` varchar(45) DEFAULT NULL,
  `Front_Indicator_LH` varchar(45) DEFAULT NULL,
  `Front_Indicator_RH` varchar(45) DEFAULT NULL,
  `Rear_Indicator_LH` varchar(45) DEFAULT NULL,
  `Rear_Indicator_RH` varchar(45) DEFAULT NULL,
  `Head_Lamp` varchar(45) DEFAULT NULL,
  `Neck_Piece` varchar(45) DEFAULT NULL,
  `Rear_Panel` varchar(45) DEFAULT NULL,
  `Drive_Motor_Cover` varchar(45) DEFAULT NULL,
  `Glove_Box` varchar(45) DEFAULT NULL,
  `Front_Decal` varchar(45) DEFAULT NULL,
  `Rear_Decal` varchar(45) DEFAULT NULL,
  `Side_Rail_LH` varchar(45) DEFAULT NULL,
  `Side_Rail_RH` varchar(45) DEFAULT NULL,
  `Final_Path` varchar(405) DEFAULT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datetime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=27737 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vision_results_test`
--

DROP TABLE IF EXISTS `vision_results_test`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vision_results_test` (
  `id` int DEFAULT NULL,
  `kit_number` int DEFAULT NULL,
  `variant_type` text,
  `color` text,
  `camera_1` text,
  `camera_2` text,
  `camera_3` text,
  `camera_4` text,
  `camera_5` text,
  `camera_6` text,
  `camera_7` text,
  `camera_8` text,
  `Instrument_Cluster` text,
  `Control_Switch_LH` text,
  `Control_Switch_RH` text,
  `Grab_Handle` text,
  `Front_Indicator_LH` text,
  `Front_Indicator_RH` text,
  `Rear_Indicator_LH` text,
  `Rear_Indicator_RH` text,
  `Head_Lamp` text,
  `Neck_Piece` text,
  `Rear_Panel` text,
  `Drive_Motor_Cover` text,
  `Glove_Box_LH` text,
  `Glove_Box_RH` text,
  `Front_Decal` text,
  `Rear_Decal` text,
  `Final_Status` text,
  `Final_Path` text,
  `comment` text,
  `bypass` text,
  `created_datetime` text,
  `updated_datetime` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vision_results_test_backup`
--

DROP TABLE IF EXISTS `vision_results_test_backup`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vision_results_test_backup` (
  `id` int NOT NULL AUTO_INCREMENT,
  `kit_number` varchar(255) NOT NULL,
  `variant_type` varchar(255) NOT NULL,
  `camera_1` varchar(255) DEFAULT NULL,
  `camera_2` varchar(255) DEFAULT NULL,
  `camera_3` varchar(255) DEFAULT NULL,
  `camera_4` varchar(255) DEFAULT NULL,
  `camera_5` varchar(255) DEFAULT NULL,
  `camera_6` varchar(255) DEFAULT NULL,
  `camera_7` varchar(255) DEFAULT NULL,
  `camera_8` varchar(255) DEFAULT NULL,
  `instrument_cluster` varchar(255) DEFAULT NULL,
  `control_switch` varchar(255) DEFAULT NULL,
  `grab_handle` varchar(255) DEFAULT NULL,
  `front_indicator_lh` varchar(255) DEFAULT NULL,
  `front_indicator_rh` varchar(255) DEFAULT NULL,
  `rear_indicator_lh` varchar(255) DEFAULT NULL,
  `rear_indicator_rh` varchar(255) DEFAULT NULL,
  `head_lamp` varchar(255) DEFAULT NULL,
  `neck_piece` varchar(255) DEFAULT NULL,
  `rear_panel` varchar(255) DEFAULT NULL,
  `glove_box_lh` varchar(255) DEFAULT NULL,
  `glove_box_rh` varchar(255) DEFAULT NULL,
  `drive_motor_cover` varchar(255) DEFAULT NULL,
  `final_status` varchar(255) DEFAULT NULL,
  `final_path` varchar(255) DEFAULT NULL,
  `comment` varchar(255) DEFAULT NULL,
  `created_datetime` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_datetime` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=180004 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping events for database 'chetak_db'
--

--
-- Dumping routines for database 'chetak_db'
--
/*!50003 DROP PROCEDURE IF EXISTS `getAllTheDataForTheExtendedKioskScreen` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`localhost` PROCEDURE `getAllTheDataForTheExtendedKioskScreen`(
    IN kitNumber INT
)
BEGIN
    DECLARE startDateTime DATETIME;
    DECLARE endDateTime DATETIME;
    DECLARE currentDate DATE;
    DECLARE currentTime TIME;

    -- Set the current date
    SET currentDate = CURDATE();

    -- Get the current time
    SET currentTime = TIME(NOW());

    -- Determine start and end time based on shift logic
    IF currentTime < '15:30:00' THEN
        SET startDateTime = CONCAT(currentDate, ' 06:00:00');
        SET endDateTime = CONCAT(currentDate, ' 15:30:00');
    ELSE
        SET startDateTime = CONCAT(currentDate, ' 15:30:00');
        SET endDateTime = CONCAT(DATE_ADD(currentDate, INTERVAL 1 DAY), ' 01:00:00');
    END IF;

    -- Fetch the required data based on dynamically calculated time range
    SELECT 
        totalData.totalKit, 
        totalData.okKit, 
        totalData.notOkKit, 
              totalData.missing,
        CASE 
            WHEN (SELECT camera_9 FROM camera_stats ORDER BY id DESC LIMIT 1) = 'NOTOK' THEN 'disconnected'
            ELSE 'connected'
        END AS kit_camera,
        CASE 
            WHEN (SELECT camera_10 FROM camera_stats ORDER BY id DESC LIMIT 1) = 'NOTOK' THEN 'disconnected'
            ELSE 'connected'
        END AS line_camera, 
        vr.*
    FROM (
        -- Count records within the dynamically determined date range
        SELECT 
            COUNT(*) AS totalKit, 
            SUM(CASE WHEN final_status = 'OK' THEN 1 ELSE 0 END) AS okKit, 
            SUM(CASE WHEN final_status = 'NOTOK' THEN 1 ELSE 0 END) AS notOkKit,
             SUM(CASE WHEN final_status = 'MISSING' THEN 1 ELSE 0 END) AS missing
        FROM vision_results
        WHERE created_datetime BETWEEN startDateTime AND endDateTime
    ) AS totalData
    CROSS JOIN (
        -- Get the latest entry for the given kitNumber in the time range
        SELECT * 
        FROM vision_results
        WHERE kit_number = kitNumber
        ORDER BY created_datetime DESC
        LIMIT 30
    ) AS vr;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `getAllTheDataForTheExtendedKioskScreenInUse` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`localhost` PROCEDURE `getAllTheDataForTheExtendedKioskScreenInUse`(
    IN kitNumber INT
)
BEGIN
    SELECT 
        totalData.totalKit, 
        totalData.okKit, 
        totalData.notOkKit, 
        CASE 
            WHEN (SELECT camera_9 FROM camera_stats ORDER BY id DESC LIMIT 1) = 'NOTOK' THEN 'disconnected'
            ELSE 'connected'
        END AS kit_camera,
        CASE 
            WHEN (SELECT camera_10 FROM camera_stats ORDER BY id DESC LIMIT 1) = 'NOTOK' THEN 'disconnected'
            ELSE 'connected'
        END AS line_camera, 
        vr.*
    FROM (
        -- Count only records created on the last entry date
        SELECT 
            COUNT(*) AS totalKit, 
            SUM(CASE WHEN final_status = 'OK' THEN 1 ELSE 0 END) AS okKit, 
            SUM(CASE WHEN final_status = 'NOTOK' THEN 1 ELSE 0 END) AS notOkKit
        FROM vision_results
        WHERE DATE(created_datetime) = (
            SELECT DATE(created_datetime) 
            FROM vision_results 
            ORDER BY created_datetime DESC 
            LIMIT 1
        )
    ) AS totalData
    CROSS JOIN (
        -- Get only the most recent record created on the last entry date
        SELECT * 
        FROM vision_results
        WHERE kit_number = kitNumber
        AND DATE(created_datetime) = (
            SELECT DATE(created_datetime) 
            FROM vision_results
            ORDER BY created_datetime DESC 
            LIMIT 1
        )
        ORDER BY created_datetime DESC
        LIMIT 1
    ) AS vr;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `getAllTheDataForTheKiosk` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`localhost` PROCEDURE `getAllTheDataForTheKiosk`(
    IN startDate DATE
)
BEGIN
    DECLARE startDateTime DATETIME;
    DECLARE endDateTime DATETIME;
    DECLARE currentDateTime TIME;
   
   IF startDate IS NULL THEN
    SET startDate = CURDATE();
   END IF;
    -- Get the current time
    SET currentDateTime = TIME(NOW());
    
    -- Set startDateTime and endDateTime based on the provided startDate and current time
    IF currentDateTime < '15:30:00' THEN
        SET startDateTime = CONCAT(startDate, ' 06:00:00');
        SET endDateTime = CONCAT(startDate, ' 15:30:00');
    ELSE
        SET startDateTime = CONCAT(startDate, ' 15:30:00');
        SET endDateTime = CONCAT(DATE_ADD(startDate, INTERVAL 1 DAY), ' 01:00:00');
    END IF;

    -- Build the dynamic query
    SET @query = CONCAT(
        'SELECT 
            totalData.totalKit, 
            totalData.okKit, 
            totalData.notOkKit,
            totalData.missing,
            CASE 
                WHEN (SELECT camera_9 FROM camera_stats ORDER BY id DESC LIMIT 1) = "NOTOK" THEN "disconnected"
                ELSE "connected"
            END AS kit_camera,
            CASE 
                WHEN (SELECT camera_10 FROM camera_stats ORDER BY id DESC LIMIT 1) = "NOTOK" THEN "disconnected"
                ELSE "connected"
            END AS line_camera, 
            vr.*
        FROM (
            SELECT 
                COUNT(*) AS totalKit, 
                SUM(CASE WHEN final_status = "OK" THEN 1 ELSE 0 END) AS okKit, 
                SUM(CASE WHEN final_status = "NOTOK" THEN 1 ELSE 0 END) AS notOkKit,
                SUM(CASE WHEN final_status = "MISSING" THEN 1 ELSE 0 END) AS missing
            FROM vision_results
            WHERE created_datetime BETWEEN "', startDateTime, '" AND "', endDateTime, '"
        ) AS totalData
        JOIN vision_results AS vr 
        ON vr.id = (
            SELECT MAX(id) 
            FROM vision_results 
        
        )'
    );

    -- Prepare and execute the dynamic query
    PREPARE stmt FROM @query;
    EXECUTE stmt;
    DEALLOCATE PREPARE stmt;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-07-29 12:35:11
