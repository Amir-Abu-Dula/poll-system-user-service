CREATE TABLE `user`(
    id INT AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    age INT NOT NULL,
    address VARCHAR(200) NOT NULL,
    joining_date DATE NOT NULL,
    is_registered BOOLEAN NOT NULL DEFAULT FALSE,
    PRIMARY KEY(id)
);

INSERT INTO `user` (first_name, last_name, email, age, address, joining_date) VALUES
('Yossi', 'Cohen', 'yossi.cohen@example.com', 34, 'Haifa, Israel', '2024-03-15'),
('Michal', 'Levi', 'michal.levi@example.com', 28, 'Tel Aviv, Israel', '2025-01-08'),
('Omer', 'Golan', 'omer.golan@example.com', 41, 'Safed, Israel', '2023-11-22');