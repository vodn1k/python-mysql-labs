-- ----------------------------------------------------------------------------
-- MySQL Workbench Migration
-- Migrated Schemata: firstModel
-- Source Schemata: firstModel
-- Created: Wed Nov 18 18:32:30 2026
-- Workbench Version: 8.0.43
-- ----------------------------------------------------------------------------

SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------------------------------------------------------
-- Schema firstModel
-- ----------------------------------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `firstModel` DEFAULT CHARACTER SET utf8mb4 ;

-- ----------------------------------------------------------------------------
-- Table firstModel.user
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `firstModel`.`user` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `firstname` VARCHAR(45) NOT NULL,
  `secondname` VARCHAR(45) NOT NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB;

-- ----------------------------------------------------------------------------
-- Table firstModel.product
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `firstModel`.`product` (
  `idproduct` INT NOT NULL AUTO_INCREMENT,
  `title` VARCHAR(100) NOT NULL,
  `description` TEXT NULL DEFAULT NULL,
  PRIMARY KEY (`idproduct`))
ENGINE = InnoDB;

-- ----------------------------------------------------------------------------
-- Table firstModel.invoice
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `firstModel`.`invoice` (
  `idinvoice` INT NOT NULL AUTO_INCREMENT,
  `userid` INT NOT NULL,
  `productid` INT NOT NULL,
  `cost` DECIMAL(10,2) NOT NULL,
  PRIMARY KEY (`idinvoice`),
  INDEX `fk_invoice_user` (`userid` ASC) VISIBLE,
  INDEX `fk_invoice_product` (`productid` ASC) VISIBLE,
  CONSTRAINT `fk_invoice_user`
    FOREIGN KEY (`userid`)
    REFERENCES `firstModel`.`user` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_invoice_product`
    FOREIGN KEY (`productid`)
    REFERENCES `firstModel`.`product` (`idproduct`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;
SET FOREIGN_KEY_CHECKS = 1;
