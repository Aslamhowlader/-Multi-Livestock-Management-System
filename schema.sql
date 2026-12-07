CREATE DATABASE IF NOT EXISTS livestock_db;
USE livestock_db;
USE livestock_db;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(200) NOT NULL,
    salt VARCHAR(50) NOT NULL,
    role ENUM('admin','user') DEFAULT 'user',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
-- ========================
-- Animal Types
-- ========================
CREATE TABLE IF NOT EXISTS animal_types (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL
);
INSERT IGNORE INTO animal_types (name) VALUES
('Cow'),('Goat'),('Sheep'),('Buffalo'),('Poultry'),('Duck'),('Other');

-- ========================
-- Animals
-- ========================
CREATE TABLE IF NOT EXISTS animals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tag_no VARCHAR(50) UNIQUE NOT NULL,
    animal_type_id INT NOT NULL,
    breed VARCHAR(50),
    gender ENUM('Male','Female') DEFAULT 'Female',
    birth_date DATE,
    weight DECIMAL(8,2),
    status ENUM('Active','Sold','Dead') DEFAULT 'Active',
    qr_code VARCHAR(100),
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (animal_type_id) REFERENCES animal_types(id),
    INDEX idx_animal_status (status),
    INDEX idx_animal_type (animal_type_id)
);

-- ========================
-- Health Records
-- ========================
CREATE TABLE IF NOT EXISTS health_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    animal_id INT NOT NULL,
    disease VARCHAR(100),
    diagnosis TEXT,
    treatment TEXT,
    vet_name VARCHAR(100),
    visit_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (animal_id) REFERENCES animals(id) ON DELETE CASCADE,
    INDEX idx_health_animal (animal_id),
    INDEX idx_health_date (visit_date)
);

-- ========================
-- Vaccinations
-- ========================
CREATE TABLE IF NOT EXISTS vaccinations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    animal_id INT NOT NULL,
    vaccine_name VARCHAR(100),
    vaccine_date DATE,
    due_date DATE,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (animal_id) REFERENCES animals(id) ON DELETE CASCADE,
    INDEX idx_vacc_animal (animal_id),
    INDEX idx_vacc_due (due_date)
);

-- ========================
-- Feeding
-- ========================
CREATE TABLE IF NOT EXISTS feeding (
    id INT AUTO_INCREMENT PRIMARY KEY,
    animal_id INT NOT NULL,
    feed_name VARCHAR(100),
    quantity DECIMAL(8,2),
    unit VARCHAR(20) DEFAULT 'kg',
    feed_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (animal_id) REFERENCES animals(id) ON DELETE CASCADE,
    INDEX idx_feed_animal (animal_id),
    INDEX idx_feed_date (feed_date)
);

-- ========================
-- Breeding
-- ========================
CREATE TABLE IF NOT EXISTS breeding (
    id INT AUTO_INCREMENT PRIMARY KEY,
    female_id INT NOT NULL,
    male_id INT,
    mating_date DATE,
    pregnancy_status ENUM('Mated','Pregnant','Not Pregnant','Delivered') DEFAULT 'Mated',
    expected_delivery DATE,
    delivery_date DATE,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (female_id) REFERENCES animals(id) ON DELETE CASCADE,
    FOREIGN KEY (male_id)   REFERENCES animals(id) ON DELETE SET NULL,
    INDEX idx_breed_female (female_id),
    INDEX idx_breed_status (pregnancy_status)
);

-- ========================
-- Production
-- ========================
CREATE TABLE IF NOT EXISTS production (
    id INT AUTO_INCREMENT PRIMARY KEY,
    animal_id INT NOT NULL,
    product_type ENUM('Milk','Egg','Weight') NOT NULL,
    quantity DECIMAL(8,2),
    unit VARCHAR(20),
    record_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (animal_id) REFERENCES animals(id) ON DELETE CASCADE,
    INDEX idx_prod_animal (animal_id),
    INDEX idx_prod_type (product_type),
    INDEX idx_prod_date (record_date)
);

-- ========================
-- Inventory
-- ========================
CREATE TABLE IF NOT EXISTS inventory (
    id INT AUTO_INCREMENT PRIMARY KEY,
    item_name VARCHAR(100) NOT NULL,
    category ENUM('Feed','Medicine','Equipment') NOT NULL,
    quantity DECIMAL(10,2) DEFAULT 0,
    unit VARCHAR(20),
    unit_price DECIMAL(10,2) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_inv_category (category)
);

-- ========================
-- Sales
-- ========================
CREATE TABLE IF NOT EXISTS sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    animal_id INT,
    item_name VARCHAR(100),
    quantity DECIMAL(10,2),
    unit_price DECIMAL(10,2),
    total DECIMAL(12,2),
    sale_date DATE,
    buyer VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (animal_id) REFERENCES animals(id) ON DELETE SET NULL,
    INDEX idx_sale_date (sale_date),
    INDEX idx_sale_animal (animal_id)
);

-- ========================
-- Purchases
-- ========================
CREATE TABLE IF NOT EXISTS purchases (
    id INT AUTO_INCREMENT PRIMARY KEY,
    animal_id INT,
    item_name VARCHAR(100),
    quantity DECIMAL(10,2),
    unit_price DECIMAL(10,2),
    total DECIMAL(12,2),
    purchase_date DATE,
    seller VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (animal_id) REFERENCES animals(id) ON DELETE SET NULL,
    INDEX idx_purch_date (purchase_date),
    INDEX idx_purch_animal (animal_id)
);

-- ========================
-- Finance
-- ========================
CREATE TABLE IF NOT EXISTS finance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    type ENUM('Income','Expense') NOT NULL,
    category VARCHAR(100),
    amount DECIMAL(12,2),
    description TEXT,
    entry_date DATE,
    reference_table VARCHAR(30),
    reference_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_fin_type (type),
    INDEX idx_fin_date (entry_date),
    INDEX idx_fin_ref (reference_table, reference_id)
);