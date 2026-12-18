CREATE SCHEMA IF NOT EXISTS shop_lab2 DEFAULT CHARACTER SET utf8mb4;
USE shop_lab2;

CREATE TABLE users (
    id INT NOT NULL AUTO_INCREMENT,
    fio VARCHAR(255) NOT NULL,
    login VARCHAR(255) UNIQUE,
    password VARCHAR(255),
    e_mail VARCHAR(255),
    type VARCHAR(45),
    PRIMARY KEY (id, fio),
    UNIQUE KEY uq_users_id (id)
) ENGINE=InnoDB;

CREATE TABLE settings (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    host VARCHAR(45),
    db VARCHAR(45),
    user VARCHAR(45),
    password VARCHAR(45)
) ENGINE=InnoDB;

CREATE TABLE shops (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    address VARCHAR(255),
    tel VARCHAR(100),
    site VARCHAR(100),
    email VARCHAR(100)
) ENGINE=InnoDB;

CREATE TABLE product_type (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) UNIQUE
) ENGINE=InnoDB;

CREATE TABLE products (
    id INT NOT NULL AUTO_INCREMENT,
    shop_id INT NOT NULL,
    type_id INT NOT NULL,
    brand VARCHAR(255),
    model VARCHAR(255),
    data TINYTEXT,
    img VARCHAR(255),
    price VARCHAR(45),
    warranty VARCHAR(45),
    PRIMARY KEY (id, shop_id, type_id),
    UNIQUE KEY uq_products_id (id),
    UNIQUE KEY uq_products_id_shop (id, shop_id),
    CONSTRAINT fk_products_shop FOREIGN KEY (shop_id) REFERENCES shops(id),
    CONSTRAINT fk_products_type FOREIGN KEY (type_id) REFERENCES product_type(id)
) ENGINE=InnoDB;

CREATE TABLE orders (
    id INT NOT NULL AUTO_INCREMENT,
    shop_id INT NOT NULL,
    product_id INT NOT NULL,
    fio INT NOT NULL,
    date DATE,
    quantity TINYINT,
    tel VARCHAR(100),
    confirm TINYINT(1),
    PRIMARY KEY (id, shop_id, product_id, fio),
    UNIQUE KEY uq_orders_id (id),
    UNIQUE KEY uq_orders_id_fio (id, fio),
    CONSTRAINT fk_orders_shop FOREIGN KEY (shop_id) REFERENCES shops(id),
    CONSTRAINT fk_orders_product FOREIGN KEY (product_id, shop_id) REFERENCES products(id, shop_id),
    CONSTRAINT fk_orders_buyer FOREIGN KEY (fio) REFERENCES users(id)
) ENGINE=InnoDB;

CREATE TABLE deliveries (
    order_id INT NOT NULL,
    fio INT NOT NULL,
    address VARCHAR(255),
    time VARCHAR(45),
    date DATE,
    confirm TINYINT(1),
    PRIMARY KEY (order_id, fio),
    UNIQUE KEY uq_deliveries_order (order_id),
    CONSTRAINT fk_deliveries_order FOREIGN KEY (order_id, fio) REFERENCES orders(id, fio)
) ENGINE=InnoDB;
