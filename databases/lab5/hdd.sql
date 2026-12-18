CREATE SCHEMA IF NOT EXISTS hdd_lab5 DEFAULT CHARACTER SET utf8mb4;
USE hdd_lab5;

CREATE TABLE manufacturer (
    maker_name VARCHAR(120) PRIMARY KEY,
    website VARCHAR(500) NOT NULL
);

CREATE TABLE disk_model (
    model_name VARCHAR(120) PRIMARY KEY,
    maker_name VARCHAR(120) NOT NULL,
    capacity_gb DECIMAL(12, 2) NOT NULL,
    spindle_rpm SMALLINT UNSIGNED NOT NULL,
    interface_type VARCHAR(40) NOT NULL,
    CONSTRAINT ck_capacity_positive CHECK (capacity_gb > 0),
    CONSTRAINT ck_spindle_positive CHECK (spindle_rpm > 0),
    CONSTRAINT fk_model_maker FOREIGN KEY (maker_name)
        REFERENCES manufacturer(maker_name) ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE disk_instance (
    serial_no VARCHAR(120) PRIMARY KEY,
    model_name VARCHAR(120) NOT NULL,
    purchased_on DATE NOT NULL,
    failed_on DATE NULL,
    notes TEXT NULL,
    CONSTRAINT ck_failure_chronology CHECK (failed_on IS NULL OR failed_on >= purchased_on),
    CONSTRAINT fk_instance_model FOREIGN KEY (model_name)
        REFERENCES disk_model(model_name) ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE VIEW hdd AS
SELECT serial_no, model_name, maker_name, website, capacity_gb, spindle_rpm,
       interface_type, purchased_on, failed_on, notes
FROM disk_instance
NATURAL JOIN disk_model
NATURAL JOIN manufacturer;
