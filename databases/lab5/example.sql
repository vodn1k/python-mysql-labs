USE hdd_lab5;
INSERT INTO manufacturer VALUES ('Example Storage','https://maker.example.test');
INSERT INTO disk_model VALUES ('D100','Example Storage',1000,7200,'SATA');
INSERT INTO disk_instance VALUES
('HDD-0001','D100','2026-02-20',NULL,NULL),
('HDD-0002','D100','2026-03-15','2026-10-28','Отказ шпинделя');
