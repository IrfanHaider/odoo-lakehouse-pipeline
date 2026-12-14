-- Simulates a day of activity in Odoo, for testing incremental extraction.
-- Run it AFTER your first two extract runs.

-- 1. Two orders confirmed (draft -> sale): Odoo updates write_date on change
UPDATE sale_order SET state = 'sale', write_date = NOW()
WHERE id IN (SELECT id FROM sale_order WHERE state = 'draft' ORDER BY id LIMIT 2);

-- 2. One customer moved city
UPDATE res_partner SET city = 'Islamabad', write_date = NOW() WHERE id = 3;

-- 3. One new order with one line
INSERT INTO sale_order VALUES (61, 'S00061', 1, NOW(), 'sale', 9000, NOW());
INSERT INTO sale_order_line
VALUES ((SELECT MAX(id) + 1 FROM sale_order_line), 61, 3, 2, 4500, 9000, NOW());
