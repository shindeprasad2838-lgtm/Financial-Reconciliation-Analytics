[33mcommit 6c4d240b538ebfea3e5189205499a31a772c7727[m[33m ([m[1;36mHEAD[m[33m -> [m[1;32mmain[m[33m, [m[1;31morigin/main[m[33m)[m
Author: Prasad Shinde <shindeprasad2838@gmail.com>
Date:   Mon Nov 30 01:55:20 2026 +0530

    Add reconciliation script, results and exceptions report

[1mdiff --git a/data/processed/reconciliation_results.csv b/data/processed/reconciliation_results.csv[m
[1mnew file mode 100644[m
[1mindex 0000000..c18783c[m
[1m--- /dev/null[m
[1m+++ b/data/processed/reconciliation_results.csv[m
[36m@@ -0,0 +1,491 @@[m
[32m+[m[32minvoice_id,po_id,vendor_id_inv,invoice_date,product_name_inv,quantity_inv,unit_price_inv,total_amount_inv,invoice_status,vendor_id_po,po_date,product_name_po,quantity_po,unit_price_po,total_amount_po,po_status,_merge,vendor_match,quantity_match,price_match,amount_match,reconciliation_status,discrepancy_amount,is_duplicate,date_invalid,final_status[m
[32m+[m[32mINV0001,PO1109,V011,2026-07-12,office chair,25,6360,159000,Paid,V011,2026-06-26,office chair,25.0,6060.0,151500.0,Closed,both,True,True,False,False,Price Mismatch,7500.0,False,False,Price Mismatch[m
[32m+[m[32mINV0002,PO1435,V002,2026-04-27,cat6 cable box,60,6170,370200,Under Review,V002,2026-04-04,cat6 cable box,60.0,5140.0,308400.0,Approved,both,True,True,False,False,Price Mismatch,61800.0,False,False,Price Mismatch[m
[32m+[m[32mINV0003,PO1238,V018,2026-03-15,cat6 cable box,80,4270,341600,Received,V018,2026-03-08,cat6 cable box,80.0,3880.0,310400.0,Approved,both,True,True,False,False,Price Mismatch,31200.0,False,False,Price Mismatch[m
[32m+[m[32mINV0004,PO1143,V010,2026-10-22,desktop computer,10,34640,346400,Under Review,V010,2026-10-17,desktop computer,10.0,32070.0,320700.0,Closed,both,True,True,False,False,Price Mismatch,25700.0,False,False,Price Mismatch[m
[32m+[m[32mINV0005,PO1225,V017,2026-09-19,desktop computer,40,31940,1277600,Received,V017,2026-08-22,desktop computer,40.0,29040.0,1161600.0,Closed,both,True,True,False,False,Price Mismatch,116000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0006,PO1269,V016,2026-06-09,network switch,20,12750,255000,Under Review,V016,2026-05-25,network switch,20.0,14170.0,283400.0,Approved,both,True,True,False,False,Price Mismatch,-28400.0,False,False,Price Mismatch[m
[32m+[m[32mINV0007,PO1007,V004,2026-08-08,a4 paper ream,40,240,9600,Under Review,V004,2026-07-10,a4 paper ream,40.0,260.0,10400.0,Approved,both,True,True,False,False,Price Mismatch,-800.0,False,False,Price Mismatch[m
[32m+[m[32mINV0008,PO1338,V016,2026-07-17,laptop,50,50500,2525000,Received,V016,2026-07-12,laptop,50.0,43910.0,2195500.0,Approved,both,True,True,False,False,Price Mismatch,329500.0,False,False,Price Mismatch[m
[32m+[m[32mINV0009,PO1138,V018,2026-02-27,monitor 24 inch,5,9310,46550,Paid,V018,2026-02-01,monitor 24 inch,5.0,8620.0,43100.0,Approved,both,True,True,False,False,Price Mismatch,3450.0,False,False,Price Mismatch[m
[32m+[m[32mINV0010,PO1294,V017,2026-02-20,cleaning service pack,20,8070,161400,Received,V017,2026-02-16,cleaning service pack,20.0,7020.0,140400.0,Closed,both,True,True,False,False,Price Mismatch,21000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0011,PO1276,V015,2026-04-02,network switch,50,15950,797500,Under Review,V015,2026-03-27,network switch,50.0,13290.0,664500.0,Approved,both,True,True,False,False,Price Mismatch,133000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0012,PO1406,V008,2026-06-26,network switch,20,13960,279200,Received,V008,2026-06-22,network switch,20.0,15170.0,303400.0,Approved,both,True,True,False,False,Price Mismatch,-24200.0,False,False,Price Mismatch[m
[32m+[m[32mINV0013,PO1257,V012,2026-02-19,desktop computer,100,36220,3622000,Paid,V012,2026-01-26,desktop computer,100.0,34500.0,3450000.0,Approved,both,True,True,False,False,Price Mismatch,172000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0014,PO1354,V011,2026-07-03,cleaning service pack,25,10930,273250,Paid,V011,2026-06-30,cleaning service pack,25.0,11880.0,297000.0,Cancelled,both,True,True,False,False,Price Mismatch,-23750.0,False,False,Price Mismatch[m
[32m+[m[32mINV0015,PO1029,V018,2026-06-16,lab microscope,100,33650,3365000,Received,V018,2026-06-13,lab microscope,100.0,30590.0,3059000.0,Approved,both,True,True,False,False,Price Mismatch,306000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0016,PO1256,V018,2026-11-06,whiteboard,50,2040,102000,Under Review,V018,2026-10-18,whiteboard,50.0,2270.0,113500.0,Closed,both,True,True,False,False,Price Mismatch,-11500.0,False,False,Price Mismatch[m
[32m+[m[32mINV0017,PO1428,V009,2026-03-29,office chair,100,8560,856000,Received,V009,2026-03-03,office chair,100.0,7780.0,778000.0,Approved,both,True,True,False,False,Price Mismatch,78000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0018,PO1216,V008,2026-07-19,cleaning service pack,10,8070,80700,Paid,V008,2026-07-12,cleaning service pack,10.0,8970.0,89700.0,Approved,both,True,True,False,False,Price Mismatch,-9000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0019,PO1290,V008,2026-04-25,standing desk,40,23010,920400,Paid,V008,2026-04-14,standing desk,40.0,21910.0,876400.0,Approved,both,True,True,False,False,Price Mismatch,44000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0020,PO1204,V010,2026-03-31,whiteboard,25,3940,98500,Paid,V010,2026-03-04,whiteboard,25.0,3580.0,89500.0,Approved,both,True,True,False,False,Price Mismatch,9000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0021,PO1485,V001,2026-03-21,desktop computer,50,40560,2028000,Under Review,V001,2026-02-21,desktop computer,50.0,33800.0,1690000.0,Approved,both,True,True,False,False,Price Mismatch,338000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0022,PO1147,V007,2026-02-20,ups 1kva,20,7630,152600,Received,V007,2026-02-15,ups 1kva,20.0,6360.0,127200.0,Approved,both,True,True,False,False,Price Mismatch,25400.0,False,False,Price Mismatch[m
[32m+[m[32mINV0023,PO1163,V009,2026-10-18,printer cartridge,30,2350,70500,Received,V009,2026-09-25,printer cartridge,30.0,2040.0,61200.0,Closed,both,True,True,False,False,Price Mismatch,9300.0,False,False,Price Mismatch[m
[32m+[m[32mINV0024,PO1283,V014,2026-07-28,cat6 cable box,5,4530,22650,Received,V014,2026-07-09,cat6 cable box,5.0,3940.0,19700.0,Approved,both,True,True,False,False,Price Mismatch,2950.0,False,False,Price Mismatch[m
[32m+[m[32mINV0025,PO1011,V011,2026-02-20,cleaning service pack,15,7110,106650,Under Review,V011,2026-01-21,cleaning service pack,15.0,6460.0,96900.0,Closed,both,True,True,False,False,Price Mismatch,9750.0,False,False,Price Mismatch[m
[32m+[m[32mINV0026,PO1390,V009,2026-05-15,monitor 24 inch,60,8350,501000,Received,V009,2026-05-07,monitor 24 inch,60.0,7950.0,477000.0,Approved,both,True,True,False,False,Price Mismatch,24000.0,False,False,Price Mismatch[m
[32m+[m[32mINV0027,PO1196,V010,2026-08-16,laptop,80,54180,4334400,Under Review,V010,2026-07-26,laptop,80.0,51600.0,4128000.0,Approved,both,True,True,False,False,Price Mismatch,206400.0,False,False,Price Mismatch[m
[32m+[m[32mINV0028,PO1105,V013,2026-08-10,printer cartridge,80,3330,266400,Paid,V013,2026-07-31,printer cartridge,80.0,3170.0,253600.0,Closed,both,True,True,False,False,Price Mismatch,12800.0,False,False,Price Mismatch[m
[32m+[m[32mINV0029,PO1398,V010,2026-06-10,software license,5,10740,53700,Paid,V010,2026-06-06,software license,5.0,10230.0,51150.0,Approved,both,True,True,False,False,Price Mismatch,2550.0,False,False,Price Mismatch[m
[32m+[m[32mINV0030,PO1050,V014,2026-10-09,ups 1kva,60,8680,520800,Received,V014,2026-09-29,ups 1kva,60.0,7890.0,473400.0,Approved,both,True,True,False,False,Price Mismatch,47400.0,False,False,Price Mismatch[m
[32m+[m[32mINV0031,PO1068,V008,2026-08-19,cleaning service pack,12,7920,95040,Paid,V008,2026-08-04,cleaning service pack,12.0,7330.0,87960.0,Approved,both,True,True,False,False,Price Mismatch,7080.0,False,False,Price Mismatch[m
[32m+[m[32mINV0032,PO1209,V018,2026-03-08,printer cartridge,15,2740,41100,Received,V018,2026-02-06,printer cartridge,15.0,3050.0,45750.0,Approved,both,True,True,False,False,Price Mismatch,-4650.0,False,False,Price Mismatch[m
[32m+[m[32mINV0033,PO1224,V001