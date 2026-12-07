-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 07, 2026 at 07:11 AM
-- Server version: 10.11.19-MariaDB
-- PHP Version: 8.3.37

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `livestock_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `animals`
--

CREATE TABLE `animals` (
  `id` int(11) NOT NULL,
  `tag_no` varchar(50) NOT NULL,
  `animal_type_id` int(11) NOT NULL,
  `breed` varchar(50) DEFAULT NULL,
  `gender` enum('Male','Female') DEFAULT 'Female',
  `birth_date` date DEFAULT NULL,
  `weight` decimal(8,2) DEFAULT NULL,
  `status` enum('Active','Sold','Dead') DEFAULT 'Active',
  `qr_code` varchar(100) DEFAULT NULL,
  `notes` text DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `animals`
--

INSERT INTO `animals` (`id`, `tag_no`, `animal_type_id`, `breed`, `gender`, `birth_date`, `weight`, `status`, `qr_code`, `notes`, `created_at`) VALUES
(1, 'COW-001', 1, 'Holstein Friesian', 'Female', '2021-03-15', 420.50, 'Active', NULL, 'High milk producer', '2026-12-06 17:25:45'),
(2, 'COW-002', 1, 'Jersey', 'Female', '2022-06-10', 350.00, 'Active', NULL, 'Good health', '2026-12-06 17:25:45'),
(3, 'COW-003', 1, 'Sahiwal', 'Female', '2020-11-20', 380.75, 'Active', NULL, 'Local breed', '2026-12-06 17:25:45'),
(4, 'COW-004', 1, 'Friesian Cross', 'Male', '2022-01-05', 450.00, 'Active', 'qr_codes\\COW-004.png', 'Breeding bull', '2026-12-06 17:25:45'),
(5, 'GOAT-001', 2, 'Black Bengal', 'Female', '2023-02-14', 28.50, 'Active', NULL, 'Twin births history', '2026-12-06 17:25:45'),
(6, 'GOAT-002', 2, 'Jamnapari', 'Male', '2022-09-08', 45.00, 'Active', NULL, 'Breeding buck', '2026-12-06 17:25:45'),
(7, 'GOAT-003', 2, 'Black Bengal', 'Female', '2023-05-22', 25.00, 'Active', NULL, 'Young doe', '2026-12-06 17:25:45'),
(8, 'SHEEP-001', 3, 'Merino', 'Female', '2022-07-18', 55.00, 'Active', NULL, 'Wool producer', '2026-12-06 17:25:45'),
(9, 'SHEEP-002', 3, 'Local Sheep', 'Male', '2023-01-30', 60.50, 'Active', NULL, 'Breeding ram', '2026-12-06 17:25:45'),
(10, 'BUFF-001', 4, 'Murrah', 'Female', '2021-08-12', 500.00, 'Active', NULL, 'High milk yield', '2026-12-06 17:25:45'),
(11, 'BUFF-002', 4, 'Nili-Ravi', 'Female', '2022-04-25', 480.75, 'Active', NULL, 'Calm temperament', '2026-12-06 17:25:45'),
(12, 'POULTRY-001', 5, 'Broiler', 'Female', '2024-01-10', 2.20, 'Active', NULL, 'Batch A', '2026-12-06 17:25:45'),
(15, 'COW-005', 1, 'Holstein', 'Female', '2021-12-01', 400.00, 'Sold', NULL, 'Sold last month', '2026-12-06 17:25:45'),
(16, 'POULTRY-004', 5, 'Broiler', 'Female', '2024-01-10', 2.20, 'Active', 'qr_codes\\POULTRY-004.png', 'Batch A', '2026-12-06 17:45:48'),
(17, 'POULTRY-006', 5, 'Broiler', 'Female', '2024-01-10', 2.20, 'Active', 'qr_codes\\POULTRY-006.png', 'Batch A', '2026-12-06 17:46:02'),
(19, 'GOAT-007', 2, 'Jamnapari', 'Male', '2022-09-08', 45.00, 'Active', 'qr_codes\\GOAT-007.png', 'Breeding buck', '2026-12-06 17:46:27'),
(21, 'GOAT-0097', 2, 'Jamnapari', 'Male', '2022-09-08', 45.00, 'Active', 'qr_codes\\GOAT-0097.png', 'Breeding buck', '2026-12-06 19:28:06'),
(23, 'GOAT-999', 2, 'Jamnapari', 'Female', '2022-09-08', 45.00, 'Sold', 'qr_codes\\GOAT-999.png', 'Breeding buck', '2026-12-07 04:59:27');

-- --------------------------------------------------------

--
-- Table structure for table `animal_types`
--

CREATE TABLE `animal_types` (
  `id` int(11) NOT NULL,
  `name` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `animal_types`
--

INSERT INTO `animal_types` (`id`, `name`) VALUES
(4, 'Buffalo'),
(1, 'Cow'),
(6, 'Duck'),
(2, 'Goat'),
(7, 'Other'),
(5, 'Poultry'),
(3, 'Sheep');

-- --------------------------------------------------------

--
-- Table structure for table `breeding`
--

CREATE TABLE `breeding` (
  `id` int(11) NOT NULL,
  `female_id` int(11) NOT NULL,
  `male_id` int(11) DEFAULT NULL,
  `mating_date` date DEFAULT NULL,
  `pregnancy_status` enum('Mated','Pregnant','Not Pregnant','Delivered') DEFAULT 'Mated',
  `expected_delivery` date DEFAULT NULL,
  `delivery_date` date DEFAULT NULL,
  `notes` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `breeding`
--

INSERT INTO `breeding` (`id`, `female_id`, `male_id`, `mating_date`, `pregnancy_status`, `expected_delivery`, `delivery_date`, `notes`) VALUES
(1, 1, 4, '2025-03-10', 'Delivered', '2025-12-10', '2025-12-08', 'Healthy calf born'),
(2, 2, 4, '2025-04-15', 'Delivered', '2026-01-15', '2026-01-10', 'Female calf'),
(3, 3, 4, '2025-08-20', 'Pregnant', '2026-05-20', NULL, 'Confirmed by vet'),
(4, 5, 6, '2025-09-01', 'Pregnant', '2026-01-28', NULL, 'Twin expected'),
(5, 7, 6, '2025-10-10', 'Mated', '2026-03-10', NULL, 'Recently mated'),
(6, 10, 11, '2025-08-05', 'Pregnant', '2026-05-05', NULL, 'First pregnancy');

-- --------------------------------------------------------

--
-- Table structure for table `feeding`
--

CREATE TABLE `feeding` (
  `id` int(11) NOT NULL,
  `animal_id` int(11) NOT NULL,
  `feed_name` varchar(100) DEFAULT NULL,
  `quantity` decimal(8,2) DEFAULT NULL,
  `unit` varchar(20) DEFAULT 'kg',
  `feed_date` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `feeding`
--

INSERT INTO `feeding` (`id`, `animal_id`, `feed_name`, `quantity`, `unit`, `feed_date`) VALUES
(1, 1, 'Green Grass', 25.00, 'kg', '2025-12-01'),
(2, 2, 'Concentrate Mix', 8.00, 'kg', '2025-12-01'),
(3, 3, 'Rice Straw', 15.00, 'kg', '2025-12-02'),
(4, 4, 'Concentrate Mix', 10.00, 'kg', '2025-12-02'),
(5, 5, 'Green Fodder', 3.00, 'kg', '2025-12-03'),
(6, 6, 'Green Fodder', 4.00, 'kg', '2025-12-03'),
(7, 7, 'Hay', 2.50, 'kg', '2025-12-04'),
(8, 8, 'Pasture Grass', 5.00, 'kg', '2025-12-04'),
(9, 10, 'Green Grass', 30.00, 'kg', '2025-12-05'),
(10, 11, 'Concentrate Mix', 12.00, 'kg', '2025-12-05'),
(11, 12, 'Poultry Feed', 1.50, 'kg', '2025-12-06'),
(14, 1, 'Green Grass', 24.00, 'kg', '2025-12-08'),
(15, 2, 'Concentrate Mix', 8.50, 'kg', '2025-12-08');

-- --------------------------------------------------------

--
-- Table structure for table `finance`
--

CREATE TABLE `finance` (
  `id` int(11) NOT NULL,
  `type` enum('Income','Expense') NOT NULL,
  `category` varchar(100) DEFAULT NULL,
  `amount` decimal(12,2) DEFAULT NULL,
  `description` text DEFAULT NULL,
  `entry_date` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `finance`
--

INSERT INTO `finance` (`id`, `type`, `category`, `amount`, `description`, `entry_date`) VALUES
(1, 'Income', 'Sale', 3500.00, 'Milk', '2025-11-15'),
(2, 'Income', 'Sale', 2400.00, 'Eggs', '2025-11-20'),
(3, 'Income', 'Sale', 55000.00, 'COW-005', '2025-11-25'),
(4, 'Income', 'Sale', 4320.00, 'Milk', '2025-11-30'),
(5, 'Income', 'Sale', 2250.00, 'Eggs', '2025-12-01'),
(6, 'Income', 'Sale', 3960.00, 'Milk', '2025-12-05'),
(7, 'Income', 'Sale', 2000.00, 'Manure', '2025-12-06'),
(8, 'Income', 'Sale', 2860.00, 'Eggs', '2025-12-08'),
(9, 'Income', 'Sale', 3600.00, 'Milk', '2025-12-10'),
(10, 'Income', 'Sale', 5000.00, 'Wool', '2025-12-12'),
(11, 'Expense', 'Purchase', 6400.00, 'Concentrate Mix', '2025-11-10'),
(12, 'Expense', 'Purchase', 2250.00, 'Rice Straw', '2025-11-12'),
(13, 'Expense', 'Purchase', 15000.00, 'GOAT-002', '2025-11-18'),
(14, 'Expense', 'Purchase', 5500.00, 'FMD Vaccine', '2025-11-20'),
(15, 'Expense', 'Purchase', 5200.00, 'Poultry Feed', '2025-11-25'),
(16, 'Expense', 'Purchase', 2800.00, 'Antibiotic Injection', '2025-12-01'),
(17, 'Expense', 'Purchase', 11500.00, 'Milking Machine', '2025-12-05'),
(18, 'Expense', 'Purchase', 4640.00, 'Layer Feed', '2025-12-08'),
(19, 'Expense', 'Veterinary', 1500.00, 'Vet visit fees', '2025-11-16'),
(20, 'Expense', 'Veterinary', 2000.00, 'Emergency treatment', '2025-12-02'),
(21, 'Expense', 'Labor', 8000.00, 'Monthly labor wage', '2025-11-30'),
(22, 'Expense', 'Labor', 8000.00, 'Monthly labor wage', '2025-12-31'),
(23, 'Expense', 'Utility', 2500.00, 'Electricity bill', '2025-11-28'),
(24, 'Expense', 'Utility', 2800.00, 'Water bill', '2025-11-28'),
(25, 'Income', 'Subsidy', 5000.00, 'Government subsidy', '2025-11-05'),
(26, 'Income', 'Other', 1500.00, 'Manure sale (bulk)', '2025-11-22'),
(27, 'Expense', 'Purchase', 46400.00, 'Layer Feed', '2025-12-08');

-- --------------------------------------------------------

--
-- Table structure for table `health_records`
--

CREATE TABLE `health_records` (
  `id` int(11) NOT NULL,
  `animal_id` int(11) NOT NULL,
  `disease` varchar(100) DEFAULT NULL,
  `diagnosis` text DEFAULT NULL,
  `treatment` text DEFAULT NULL,
  `vet_name` varchar(100) DEFAULT NULL,
  `visit_date` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `health_records`
--

INSERT INTO `health_records` (`id`, `animal_id`, `disease`, `diagnosis`, `treatment`, `vet_name`, `visit_date`) VALUES
(2, 1, 'Mastitis', 'Bacterial infection in udder', 'Antibiotic course 5 days', 'Dr. Rahman', '2025-09-15'),
(3, 2, 'Foot Rot', 'Bacterial infection in hoof', 'Foot bath + antibiotics', 'Dr. Karim', '2025-10-05'),
(4, 3, 'Milk Fever', 'Calcium deficiency post-calving', 'Calcium injection', 'Dr. Rahman', '2025-10-22'),
(5, 4, 'Wound', 'Minor cut on leg', 'Antiseptic dressing', 'Dr. Hasan', '2025-11-08'),
(6, 5, 'Pneumonia', 'Respiratory infection', 'Antibiotic + supportive care', 'Dr. Karim', '2025-11-20'),
(7, 6, 'Diarrhea', 'Digestive upset', 'Oral rehydration + medicine', 'Dr. Rahman', '2025-12-01'),
(8, 10, 'Mastitis', 'Subclinical mastitis', 'Intramammary antibiotic', 'Dr. Hasan', '2025-12-05'),
(9, 11, 'Lameness', 'Joint inflammation', 'Anti-inflammatory', 'Dr. Karim', '2025-12-08'),
(10, 11, 'Lameness', 'Joint inflammation', 'Anti-inflammatory', 'Dr. Karim', '2025-12-08'),
(12, 12, 'Lameness', 'Joint inflammation', 'Anti-inflammatory', 'Dr. Karim', '2025-12-08'),
(15, 10, 'Lameness', 'Joint inflammation', 'Anti-inflammatory', 'Dr. Karim', '2025-12-08');

-- --------------------------------------------------------

--
-- Table structure for table `inventory`
--

CREATE TABLE `inventory` (
  `id` int(11) NOT NULL,
  `item_name` varchar(100) NOT NULL,
  `category` enum('Feed','Medicine','Equipment') NOT NULL,
  `quantity` decimal(10,2) DEFAULT 0.00,
  `unit` varchar(20) DEFAULT NULL,
  `unit_price` decimal(10,2) DEFAULT 0.00
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `inventory`
--

INSERT INTO `inventory` (`id`, `item_name`, `category`, `quantity`, `unit`, `unit_price`) VALUES
(1, 'Green Grass', 'Feed', 500.00, 'kg', 5.00),
(2, 'Concentrate Mix', 'Feed', 200.00, 'kg', 35.00),
(3, 'Rice Straw', 'Feed', 300.00, 'kg', 8.00),
(4, 'Poultry Feed', 'Feed', 80.00, 'kg', 55.00),
(5, 'Layer Feed', 'Feed', 60.00, 'kg', 60.00),
(6, 'FMD Vaccine', 'Medicine', 50.00, 'vial', 120.00),
(7, 'Antibiotic Injection', 'Medicine', 30.00, 'vial', 150.00),
(8, 'Deworming Tablet', 'Medicine', 3.00, 'pack', 80.00),
(9, 'Feeding Trough', 'Equipment', 15.00, 'pc', 450.00),
(10, 'Milking Machine', 'Equipment', 2.00, 'pc', 12000.00);

-- --------------------------------------------------------

--
-- Table structure for table `production`
--

CREATE TABLE `production` (
  `id` int(11) NOT NULL,
  `animal_id` int(11) NOT NULL,
  `product_type` enum('Milk','Egg','Weight') NOT NULL,
  `quantity` decimal(8,2) DEFAULT NULL,
  `unit` varchar(20) DEFAULT NULL,
  `record_date` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `production`
--

INSERT INTO `production` (`id`, `animal_id`, `product_type`, `quantity`, `unit`, `record_date`) VALUES
(1, 1, 'Milk', 18.50, 'L', '2025-12-01'),
(2, 1, 'Milk', 19.00, 'L', '2025-12-02'),
(3, 1, 'Milk', 17.80, 'L', '2025-12-03'),
(4, 2, 'Milk', 14.20, 'L', '2025-12-01'),
(5, 2, 'Milk', 15.00, 'L', '2025-12-02'),
(6, 3, 'Milk', 12.50, 'L', '2025-12-01'),
(7, 10, 'Milk', 22.00, 'L', '2025-12-01'),
(8, 10, 'Milk', 21.50, 'L', '2025-12-02'),
(9, 11, 'Milk', 20.00, 'L', '2025-12-01'),
(10, 12, 'Egg', 45.00, 'pc', '2025-12-01'),
(11, 12, 'Egg', 42.00, 'pc', '2025-12-02'),
(16, 5, 'Weight', 28.50, 'kg', '2025-12-01'),
(17, 6, 'Weight', 46.00, 'kg', '2025-12-01'),
(18, 7, 'Weight', 25.50, 'kg', '2025-12-01'),
(19, 8, 'Weight', 56.00, 'kg', '2025-12-01'),
(20, 9, 'Weight', 61.00, 'kg', '2025-12-01');

-- --------------------------------------------------------

--
-- Table structure for table `purchases`
--

CREATE TABLE `purchases` (
  `id` int(11) NOT NULL,
  `animal_id` int(11) DEFAULT NULL,
  `item_name` varchar(100) DEFAULT NULL,
  `quantity` decimal(10,2) DEFAULT NULL,
  `unit_price` decimal(10,2) DEFAULT NULL,
  `total` decimal(12,2) DEFAULT NULL,
  `purchase_date` date DEFAULT NULL,
  `seller` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `purchases`
--

INSERT INTO `purchases` (`id`, `animal_id`, `item_name`, `quantity`, `unit_price`, `total`, `purchase_date`, `seller`) VALUES
(1, NULL, 'Concentrate Mix', 200.00, 32.00, 6400.00, '2025-11-10', 'Feed Supplier Co.'),
(2, NULL, 'Rice Straw', 300.00, 7.50, 2250.00, '2025-11-12', 'Local Farmer'),
(3, 6, 'GOAT-002', 1.00, 15000.00, 15000.00, '2025-11-18', 'Goat Farm BD'),
(4, NULL, 'FMD Vaccine', 50.00, 110.00, 5500.00, '2025-11-20', 'Pharma Ltd.'),
(5, NULL, 'Poultry Feed', 100.00, 52.00, 5200.00, '2025-11-25', 'Feed Supplier Co.'),
(6, NULL, 'Antibiotic Injection', 20.00, 140.00, 2800.00, '2025-12-01', 'Pharma Ltd.'),
(7, NULL, 'Milking Machine', 1.00, 11500.00, 11500.00, '2025-12-05', 'Equipment Mart'),
(8, NULL, 'Layer Feed', 80.00, 58.00, 4640.00, '2025-12-08', 'Feed Supplier Co.');

-- --------------------------------------------------------

--
-- Table structure for table `sales`
--

CREATE TABLE `sales` (
  `id` int(11) NOT NULL,
  `animal_id` int(11) DEFAULT NULL,
  `item_name` varchar(100) DEFAULT NULL,
  `quantity` decimal(10,2) DEFAULT NULL,
  `unit_price` decimal(10,2) DEFAULT NULL,
  `total` decimal(12,2) DEFAULT NULL,
  `sale_date` date DEFAULT NULL,
  `buyer` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sales`
--

INSERT INTO `sales` (`id`, `animal_id`, `item_name`, `quantity`, `unit_price`, `total`, `sale_date`, `buyer`) VALUES
(1, NULL, 'Milk', 50.00, 70.00, 3500.00, '2025-11-15', 'Local Dairy'),
(2, NULL, 'Eggs', 200.00, 12.00, 2400.00, '2025-11-20', 'City Market'),
(3, 15, 'COW-005', 1.00, 55000.00, 55000.00, '2025-11-25', 'Rahim Traders'),
(4, NULL, 'Milk', 60.00, 72.00, 4320.00, '2025-11-30', 'Local Dairy'),
(5, NULL, 'Eggs', 180.00, 12.50, 2250.00, '2025-12-01', 'City Market'),
(6, NULL, 'Milk', 55.00, 72.00, 3960.00, '2025-12-05', 'Local Dairy'),
(7, NULL, 'Manure', 100.00, 20.00, 2000.00, '2025-12-06', 'Farmer Ali'),
(8, NULL, 'Eggs', 220.00, 13.00, 2860.00, '2025-12-08', 'City Market'),
(9, NULL, 'Milk', 48.00, 75.00, 3600.00, '2025-12-10', 'Local Dairy'),
(10, NULL, 'Wool', 10.00, 500.00, 5000.00, '2025-12-12', 'Textile Co.');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(200) NOT NULL,
  `salt` varchar(50) NOT NULL,
  `role` enum('admin','user') DEFAULT 'user',
  `created_at` timestamp NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password_hash`, `salt`, `role`, `created_at`) VALUES
(1, 'admin', '1c0a6ea5ff66ace3ac0b09283010f93bc2f8c613f8af7c53dc3f0c9c44f9fefa', '33313a7c359dcdb78c8c563228bf57d0', 'admin', '2026-12-07 04:12:59');

-- --------------------------------------------------------

--
-- Table structure for table `vaccinations`
--

CREATE TABLE `vaccinations` (
  `id` int(11) NOT NULL,
  `animal_id` int(11) NOT NULL,
  `vaccine_name` varchar(100) DEFAULT NULL,
  `vaccine_date` date DEFAULT NULL,
  `due_date` date DEFAULT NULL,
  `notes` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `vaccinations`
--

INSERT INTO `vaccinations` (`id`, `animal_id`, `vaccine_name`, `vaccine_date`, `due_date`, `notes`) VALUES
(1, 1, 'FMD Vaccine', '2025-06-15', '2025-12-15', 'Bi-annual'),
(2, 2, 'FMD Vaccine', '2025-06-20', '2025-12-20', 'Bi-annual'),
(3, 3, 'Anthrax', '2025-07-10', '2026-01-10', 'Annual'),
(4, 4, 'FMD Vaccine', '2025-08-01', '2026-02-01', 'Bi-annual'),
(5, 5, 'PPR Vaccine', '2025-09-05', '2026-03-05', 'For goats'),
(6, 6, 'PPR Vaccine', '2025-09-10', '2026-03-10', 'For goats'),
(7, 10, 'FMD Vaccine', '2025-07-25', '2026-01-25', 'Bi-annual'),
(8, 11, 'HS Vaccine', '2025-08-15', '2026-02-15', 'Annual'),
(9, 12, 'Newcastle Disease', '2025-10-01', '2025-12-25', 'For poultry'),
(11, 10, 'Newcastle Disease', '2025-10-01', '2025-12-25', 'For poultry');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `animals`
--
ALTER TABLE `animals`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `tag_no` (`tag_no`),
  ADD KEY `animal_type_id` (`animal_type_id`);

--
-- Indexes for table `animal_types`
--
ALTER TABLE `animal_types`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `breeding`
--
ALTER TABLE `breeding`
  ADD PRIMARY KEY (`id`),
  ADD KEY `female_id` (`female_id`);

--
-- Indexes for table `feeding`
--
ALTER TABLE `feeding`
  ADD PRIMARY KEY (`id`),
  ADD KEY `animal_id` (`animal_id`);

--
-- Indexes for table `finance`
--
ALTER TABLE `finance`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `health_records`
--
ALTER TABLE `health_records`
  ADD PRIMARY KEY (`id`),
  ADD KEY `animal_id` (`animal_id`);

--
-- Indexes for table `inventory`
--
ALTER TABLE `inventory`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `production`
--
ALTER TABLE `production`
  ADD PRIMARY KEY (`id`),
  ADD KEY `animal_id` (`animal_id`);

--
-- Indexes for table `purchases`
--
ALTER TABLE `purchases`
  ADD PRIMARY KEY (`id`),
  ADD KEY `animal_id` (`animal_id`);

--
-- Indexes for table `sales`
--
ALTER TABLE `sales`
  ADD PRIMARY KEY (`id`),
  ADD KEY `animal_id` (`animal_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `vaccinations`
--
ALTER TABLE `vaccinations`
  ADD PRIMARY KEY (`id`),
  ADD KEY `animal_id` (`animal_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `animals`
--
ALTER TABLE `animals`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=25;

--
-- AUTO_INCREMENT for table `animal_types`
--
ALTER TABLE `animal_types`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=584;

--
-- AUTO_INCREMENT for table `breeding`
--
ALTER TABLE `breeding`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `feeding`
--
ALTER TABLE `feeding`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT for table `finance`
--
ALTER TABLE `finance`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=28;

--
-- AUTO_INCREMENT for table `health_records`
--
ALTER TABLE `health_records`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT for table `inventory`
--
ALTER TABLE `inventory`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `production`
--
ALTER TABLE `production`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `purchases`
--
ALTER TABLE `purchases`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `sales`
--
ALTER TABLE `sales`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `vaccinations`
--
ALTER TABLE `vaccinations`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `animals`
--
ALTER TABLE `animals`
  ADD CONSTRAINT `animals_ibfk_1` FOREIGN KEY (`animal_type_id`) REFERENCES `animal_types` (`id`);

--
-- Constraints for table `breeding`
--
ALTER TABLE `breeding`
  ADD CONSTRAINT `breeding_ibfk_1` FOREIGN KEY (`female_id`) REFERENCES `animals` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `feeding`
--
ALTER TABLE `feeding`
  ADD CONSTRAINT `feeding_ibfk_1` FOREIGN KEY (`animal_id`) REFERENCES `animals` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `health_records`
--
ALTER TABLE `health_records`
  ADD CONSTRAINT `health_records_ibfk_1` FOREIGN KEY (`animal_id`) REFERENCES `animals` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `production`
--
ALTER TABLE `production`
  ADD CONSTRAINT `production_ibfk_1` FOREIGN KEY (`animal_id`) REFERENCES `animals` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `purchases`
--
ALTER TABLE `purchases`
  ADD CONSTRAINT `purchases_ibfk_1` FOREIGN KEY (`animal_id`) REFERENCES `animals` (`id`) ON DELETE SET NULL;

--
-- Constraints for table `sales`
--
ALTER TABLE `sales`
  ADD CONSTRAINT `sales_ibfk_1` FOREIGN KEY (`animal_id`) REFERENCES `animals` (`id`) ON DELETE SET NULL;

--
-- Constraints for table `vaccinations`
--
ALTER TABLE `vaccinations`
  ADD CONSTRAINT `vaccinations_ibfk_1` FOREIGN KEY (`animal_id`) REFERENCES `animals` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
