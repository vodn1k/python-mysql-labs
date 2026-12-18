USE shop_lab2;

ALTER TABLE users ADD COLUMN registered_on DATE;
ALTER TABLE settings ADD COLUMN profile_name VARCHAR(64);
ALTER TABLE shops ADD COLUMN opens_at TIME;
ALTER TABLE product_type ADD COLUMN external_code VARCHAR(16);
ALTER TABLE products ADD COLUMN stock_count SMALLINT UNSIGNED;
ALTER TABLE orders ADD COLUMN order_note VARCHAR(160);
ALTER TABLE deliveries ADD COLUMN tracking_code VARCHAR(32);

INSERT INTO users (id, fio, login, type, registered_on) VALUES
    (1, 'Иван Тестов', 'buyer1', 'buyer', '2026-11-01'),
    (2, 'Ольга Тестова', 'buyer2', 'buyer', '2026-11-02');
INSERT INTO settings (id, host, db, profile_name) VALUES
    (1, 'localhost', 'shop_lab2', 'Учебный'),
    (2, 'localhost', 'shop_lab2_test', 'Проверка');
INSERT INTO shops (id, name, opens_at) VALUES
    (1, 'Техника', '09:00:00'), (2, 'Комплектующие', '10:00:00');
INSERT INTO product_type (id, name, external_code) VALUES
    (1, 'Хранение данных', 'STORAGE'), (2, 'Периферия', 'PERIPH');
INSERT INTO products (id, shop_id, type_id, brand, model, price, stock_count) VALUES
    (1, 1, 1, 'Example', 'Disk One', '4990', 8),
    (2, 2, 2, 'Example', 'Key Two', '2990', 16);
INSERT INTO orders (id, shop_id, product_id, fio, date, quantity, confirm, order_note) VALUES
    (1, 1, 1, 1, '2026-11-17', 1, 1, 'Оплачено'),
    (2, 2, 2, 2, '2026-11-18', 2, 0, 'Ожидает подтверждения');
INSERT INTO deliveries (order_id, fio, address, time, date, confirm, tracking_code) VALUES
    (1, 1, 'Учебный адрес 1', '12:00–15:00', '2026-11-19', 1, 'TEST-1'),
    (2, 2, 'Учебный адрес 2', '14:00–18:00', '2026-11-20', 0, 'TEST-2');
