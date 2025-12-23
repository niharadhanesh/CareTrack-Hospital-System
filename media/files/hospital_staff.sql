-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Feb 08, 2025 at 04:33 AM
-- Server version: 8.0.31
-- PHP Version: 8.0.26

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `hospitalmanagementpython`
--

-- --------------------------------------------------------

--
-- Table structure for table `hospital_staff`
--

DROP TABLE IF EXISTS `hospital_staff`;
CREATE TABLE IF NOT EXISTS `hospital_staff` (
  `id` int NOT NULL AUTO_INCREMENT,
  `staff_id` varchar(50) NOT NULL,
  `role` varchar(50) NOT NULL,
  `designation` varchar(50) NOT NULL,
  `department` varchar(50) NOT NULL,
  `doctor_department` varchar(50) DEFAULT NULL,
  `specialist` varchar(100) DEFAULT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) DEFAULT NULL,
  `father_name` varchar(100) DEFAULT NULL,
  `mother_name` varchar(100) DEFAULT NULL,
  `gender` varchar(10) NOT NULL,
  `marital_status` varchar(50) DEFAULT NULL,
  `blood_group` varchar(5) DEFAULT NULL,
  `dob` date NOT NULL,
  `date_of_joining` date DEFAULT NULL,
  `phone` varchar(15) DEFAULT NULL,
  `emergency_contact` varchar(15) DEFAULT NULL,
  `email` varchar(254) NOT NULL,
  `photo` varchar(100) DEFAULT NULL,
  `current_address` longtext,
  `permanent_address` longtext,
  `qualification` varchar(200) DEFAULT NULL,
  `work_experience` int NOT NULL,
  `specialization` varchar(100) DEFAULT NULL,
  `note` longtext,
  `pan_number` varchar(20) DEFAULT NULL,
  `national_id_number` varchar(20) DEFAULT NULL,
  `local_id_number` varchar(20) DEFAULT NULL,
  `reference_contact` varchar(15) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `staff_id` (`staff_id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=MyISAM AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb3;

--
-- Dumping data for table `hospital_staff`
--

INSERT INTO `hospital_staff` (`id`, `staff_id`, `role`, `designation`, `department`, `doctor_department`, `specialist`, `first_name`, `last_name`, `father_name`, `mother_name`, `gender`, `marital_status`, `blood_group`, `dob`, `date_of_joining`, `phone`, `emergency_contact`, `email`, `photo`, `current_address`, `permanent_address`, `qualification`, `work_experience`, `specialization`, `note`, `pan_number`, `national_id_number`, `local_id_number`, `reference_contact`) VALUES
(1, 'S001', 'Doctor', 'Senior Surgeon', 'Surgery', 'Cardiology', 'Heart Specialist', 'John', 'Doe', 'Richard Doe', 'Mary Doe', 'Male', 'Married', 'O+', '1975-06-15', '2010-05-20', '9876543210', '8765432109', 'johndoe@example.com', NULL, '123 Main St', '456 Park Ave', 'MBBS, MS', 15, 'Cardiac Surgery', 'Highly experienced', 'PN001', 'NID001', 'LID001', '9876543210'),
(2, 'S002', 'Nurse', 'Senior Nurse', 'Emergency', NULL, NULL, 'Jane', 'Smith', 'Robert Smith', 'Laura Smith', 'Female', 'Single', 'A-', '1982-04-22', '2012-08-15', '9765432109', '8654321098', 'janesmith@example.com', NULL, '789 Elm St', '321 Oak St', 'B.Sc Nursing', 12, 'Emergency Care', 'Expert in ICU care', 'PN002', 'NID002', 'LID002', '9765432109'),
(3, 'S003', 'Lab Technician', 'Medical Lab Tech', 'Pathology', NULL, NULL, 'Michael', 'Johnson', 'Samuel Johnson', 'Sarah Johnson', 'Male', 'Married', 'B+', '1985-09-30', '2015-02-10', '9654321098', '8543210987', 'michaelj@example.com', NULL, '654 Maple St', '123 Oak St', 'B.Sc Medical Lab Tech', 9, 'Clinical Pathology', 'Handles complex lab tests', 'PN003', 'NID003', 'LID003', '9654321098'),
(4, 'S004', 'Pharmacist', 'Chief Pharmacist', 'Pharmacy', NULL, NULL, 'Emily', 'Davis', 'George Davis', 'Anna Davis', 'Female', 'Married', 'AB-', '1990-07-15', '2018-06-05', '9543210987', '8432109876', 'emilyd@example.com', NULL, '987 Pine St', '654 Birch St', 'B.Pharm, M.Pharm', 6, 'Pharmaceutical Management', 'Manages hospital pharmacy', 'PN004', 'NID004', 'LID004', '9543210987'),
(5, 'S005', 'Admin', 'Hospital Administrator', 'Administration', NULL, NULL, 'David', 'Wilson', 'Henry Wilson', 'Olivia Wilson', 'Male', 'Single', 'O-', '1980-12-01', '2008-11-10', '9432109876', '8321098765', 'davidw@example.com', NULL, '963 Cedar St', '741 Redwood St', 'MBA Healthcare', 18, 'Hospital Management', 'Oversees hospital operations', 'PN005', 'NID005', 'LID005', '9432109876'),
(6, 'STF001', 'Doctor', 'Surgeon', 'Surgery', 'General Surgery', 'Cardiac Surgeon', 'Johny', 'Doe', 'Richard Doe', 'Mary Doe', 'Male', 'Married', 'O+', '1980-05-12', '2010-08-15', '9876543210', '9876501234', 'john.doe@example.com', NULL, '123 Main Street, City', '456 Permanent Street, City', 'MBBS, MS', 15, 'Cardiac Surgery', NULL, 'ABCDE1234F', '1234567890', 'LOC123456', '9988776655'),
(7, 'STF002', 'Nurse', 'Senior Nurse', 'Nursing', NULL, NULL, 'Emily', 'Clarky', 'Robert Clark', 'Susan Clark', 'Female', 'Single', 'A+', '1990-02-20', '2015-09-10', '9876543211', '9876501235', 'emily.clark@example.com', NULL, '234 Maple Avenue, City', '678 Permanent Road, City', 'BSc Nursing', 8, NULL, NULL, 'FGHIJ5678K', '0987654321', 'LOC987654', '8877665544'),
(8, 'STF003', 'Admin', 'HR Manager', 'Human Resources', NULL, NULL, 'Michaele', 'Brown', 'Daniel Brown', 'Nancy Brown', 'Male', 'Married', 'B+', '1985-11-30', '2012-06-20', '9876543212', '9876501236', 'michael.brown@example.com', NULL, '789 Oak Lane, City', '321 Permanent Blvd, City', 'MBA HR', 12, NULL, NULL, 'JKLMN9012P', '5678901234', 'LOC567890', '7766554433'),
(9, 'STF004', 'Technician', 'Lab Technician', 'Laboratory', NULL, NULL, 'Sophia', 'Williams', 'Henry Williams', 'Alice Williams', 'Female', 'Single', 'AB+', '1995-07-14', '2018-10-05', '9876543213', '9876501237', 'sophia.williams@example.com', NULL, '987 Birch Street, City', '543 Permanent Ave, City', 'Diploma in Lab Technology', 5, NULL, NULL, 'OPQRS3456T', '6789012345', 'LOC345678', '6655443322'),
(10, 'STF005', 'Doctor', 'Physician', 'Medicine', 'General Medicine', 'General Physician', 'David', 'John', 'William Johnson', 'Emma Johnson', 'Male', 'Married', 'O-', '1978-03-25', '2005-07-18', '9876543214', '9876501238', 'david.johnson@example.com', NULL, '147 Pine Street, City', '258 Permanent Road, City', 'MBBS', 20, 'General Medicine', NULL, 'UVWXY6789Z', '7890123456', 'LOC789012', '5544332211');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
