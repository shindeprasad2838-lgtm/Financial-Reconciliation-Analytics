CREATE VIEW reconciliation_status AS
SELECT
  i.row_id, i.invoice_id, i.po_id, i.vendor_id,
  i.total_amount AS invoice_amount,
  p.total_amount AS po_amount,
  i.total_amount - p.total_amount AS discrepancy_amount,
  CASE
    WHEN p.po_id IS NULL THEN 'Missing PO'
    WHEN ROW_NUMBER() OVER (
           PARTITION BY i.po_id, i.vendor_id, i.quantity, i.unit_price
           ORDER BY i.row_id) > 1 THEN 'Duplicate Invoice'
    WHEN i.vendor_id <> p.vendor_id THEN 'Vendor Mismatch'
    WHEN i.quantity <> p.quantity THEN 'Quantity Mismatch'
    WHEN i.unit_price <> p.unit_price THEN 'Price Mismatch'
    WHEN i.invoice_date < p.po_date THEN 'Invalid Date'
    ELSE 'Matched'
  END AS final_status
FROM invoices i
LEFT JOIN purchase_orders p ON i.po_id = p.po_id;

SELECT final_status, COUNT(*) AS invoices
FROM reconciliation_status
GROUP BY final_status
ORDER BY invoices DESC;

-- Vendors with the most exceptions
SELECT v.vendor_name, COUNT(*) AS exceptions
FROM reconciliation_status r
JOIN vendors v ON v.vendor_id = r.vendor_id
WHERE r.final_status <> 'Matched'
GROUP BY v.vendor_name
ORDER BY exceptions DESC;

-- Money difference by problem type
SELECT final_status, SUM(discrepancy_amount) AS total_discrepancy
FROM reconciliation_status
GROUP BY final_status;

-- POs that have no invoice (expect 65)
SELECT p.po_id, p.vendor_id, p.total_amount
FROM purchase_orders p
LEFT JOIN invoices i ON i.po_id = p.po_id
WHERE i.po_id IS NULL;