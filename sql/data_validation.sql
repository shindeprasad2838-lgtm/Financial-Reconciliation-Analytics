SELECT 'vendors' AS tbl, COUNT(*) AS n FROM vendors
UNION ALL SELECT 'purchase_orders', COUNT(*) FROM purchase_orders
UNION ALL SELECT 'invoices', COUNT(*) FROM invoices;
-- expect 20, 500, 490

SELECT COUNT(*) AS blank_po FROM invoices WHERE po_id IS NULL;
-- expect 10

SELECT COUNT(*) AS invalid_po
FROM invoices i LEFT JOIN purchase_orders p ON i.po_id = p.po_id
WHERE i.po_id IS NOT NULL AND p.po_id IS NULL;
-- expect 15

SELECT invoice_id, COUNT(*) AS copies
FROM invoices GROUP BY invoice_id HAVING COUNT(*) > 1;
-- expect 15 rows