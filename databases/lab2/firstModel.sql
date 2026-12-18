CREATE SCHEMA IF NOT EXISTS firstModel DEFAULT CHARACTER SET utf8mb4;
USE firstModel;

CREATE TABLE user (
    id INT NOT NULL AUTO_INCREMENT,
    firstname VARCHAR(45) NOT NULL,
    secondname VARCHAR(45) NOT NULL,
    PRIMARY KEY (id)
) ENGINE=InnoDB;

CREATE TABLE product (
    idproduct INT NOT NULL AUTO_INCREMENT,
    title VARCHAR(100) NOT NULL,
    description TEXT NULL,
    PRIMARY KEY (idproduct)
) ENGINE=InnoDB;

CREATE TABLE invoice (
    idinvoice INT NOT NULL AUTO_INCREMENT,
    userid INT NOT NULL,
    productid INT NOT NULL,
    cost DECIMAL(10, 2) NOT NULL,
    PRIMARY KEY (idinvoice),
    CONSTRAINT fk_invoice_user FOREIGN KEY (userid)
        REFERENCES user(id) ON UPDATE NO ACTION ON DELETE NO ACTION,
    CONSTRAINT fk_invoice_product FOREIGN KEY (productid)
        REFERENCES product(idproduct) ON UPDATE NO ACTION ON DELETE NO ACTION
) ENGINE=InnoDB;
