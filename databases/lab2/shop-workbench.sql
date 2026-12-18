-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema shop_lab2
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema shop_lab2
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `shop_lab2` DEFAULT CHARACTER SET utf8mb4 ;
USE `shop_lab2` ;

-- -----------------------------------------------------
-- Table `shop_lab2`.`users`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `shop_lab2`.`users` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `fio` VARCHAR(255) NOT NULL,
  `login` VARCHAR(255) NULL DEFAULT NULL,
  `password` VARCHAR(255) NULL DEFAULT NULL,
  `e_mail` VARCHAR(255) NULL DEFAULT NULL,
  `type` VARCHAR(45) NULL DEFAULT NULL,
  UNIQUE INDEX (`login` ASC) VISIBLE,
  PRIMARY KEY (`id`, `fio`),
  UNIQUE INDEX `uq_users_id` (`id` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `shop_lab2`.`settings`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `shop_lab2`.`settings` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `host` VARCHAR(45) NULL DEFAULT NULL,
  `db` VARCHAR(45) NULL DEFAULT NULL,
  `user` VARCHAR(45) NULL DEFAULT NULL,
  `password` VARCHAR(45) NULL DEFAULT NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `shop_lab2`.`shops`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `shop_lab2`.`shops` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(255) NULL DEFAULT NULL,
  `address` VARCHAR(255) NULL DEFAULT NULL,
  `tel` VARCHAR(100) NULL DEFAULT NULL,
  `site` VARCHAR(100) NULL DEFAULT NULL,
  `email` VARCHAR(100) NULL DEFAULT NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `shop_lab2`.`product_type`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `shop_lab2`.`product_type` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(255) NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX (`name` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `shop_lab2`.`products`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `shop_lab2`.`products` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `shop_id` INT NOT NULL,
  `type_id` INT NOT NULL,
  `brand` VARCHAR(255) NULL DEFAULT NULL,
  `model` VARCHAR(255) NULL DEFAULT NULL,
  `data` TINYTEXT NULL DEFAULT NULL,
  `img` VARCHAR(255) NULL DEFAULT NULL,
  `price` VARCHAR(45) NULL DEFAULT NULL,
  `warranty` VARCHAR(45) NULL DEFAULT NULL,
  PRIMARY KEY (`id`, `shop_id`, `type_id`),
  UNIQUE INDEX `uq_products_id` (`id` ASC) VISIBLE,
  UNIQUE INDEX `uq_products_id_shop` (`id` ASC, `shop_id` ASC) VISIBLE,
  INDEX `fk_products_shop` (`shop_id` ASC) VISIBLE,
  INDEX `fk_products_type` (`type_id` ASC) VISIBLE,
  CONSTRAINT `fk_products_shop`
    FOREIGN KEY (`shop_id`)
    REFERENCES `shop_lab2`.`shops` (`id`),
  CONSTRAINT `fk_products_type`
    FOREIGN KEY (`type_id`)
    REFERENCES `shop_lab2`.`product_type` (`id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `shop_lab2`.`orders`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `shop_lab2`.`orders` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `shop_id` INT NOT NULL,
  `product_id` INT NOT NULL,
  `fio` INT NOT NULL,
  `date` DATE NULL DEFAULT NULL,
  `quantity` TINYINT NULL DEFAULT NULL,
  `tel` VARCHAR(100) NULL DEFAULT NULL,
  `confirm` TINYINT(1) NULL DEFAULT NULL,
  PRIMARY KEY (`id`, `shop_id`, `product_id`, `fio`),
  UNIQUE INDEX `uq_orders_id` (`id` ASC) VISIBLE,
  UNIQUE INDEX `uq_orders_id_fio` (`id` ASC, `fio` ASC) VISIBLE,
  INDEX `fk_orders_shop` (`shop_id` ASC) VISIBLE,
  INDEX `fk_orders_product` (`product_id` ASC, `shop_id` ASC) VISIBLE,
  INDEX `fk_orders_buyer` (`fio` ASC) VISIBLE,
  CONSTRAINT `fk_orders_shop`
    FOREIGN KEY (`shop_id`)
    REFERENCES `shop_lab2`.`shops` (`id`),
  CONSTRAINT `fk_orders_product`
    FOREIGN KEY (`product_id` , `shop_id`)
    REFERENCES `shop_lab2`.`products` (`id` , `shop_id`),
  CONSTRAINT `fk_orders_buyer`
    FOREIGN KEY (`fio`)
    REFERENCES `shop_lab2`.`users` (`id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `shop_lab2`.`deliveries`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `shop_lab2`.`deliveries` (
  `order_id` INT NOT NULL,
  `fio` INT NOT NULL,
  `address` VARCHAR(255) NULL DEFAULT NULL,
  `time` VARCHAR(45) NULL DEFAULT NULL,
  `date` DATE NULL DEFAULT NULL,
  `confirm` TINYINT(1) NULL DEFAULT NULL,
  PRIMARY KEY (`order_id`, `fio`),
  UNIQUE INDEX `uq_deliveries_order` (`order_id` ASC) VISIBLE,
  CONSTRAINT `fk_deliveries_order`
    FOREIGN KEY (`order_id` , `fio`)
    REFERENCES `shop_lab2`.`orders` (`id` , `fio`))
ENGINE = InnoDB;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
