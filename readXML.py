import pandas as pd
import xml.etree.ElementTree as ET
import glob
import os

# โฟลเดอร์ที่เก็บไฟล์ XML
xml_folder = r"D:\Intern_workshop\Python\XML"  # เปลี่ยนตามโฟลเดอร์จริง

# หาไฟล์ XML ทั้งหมดในโฟลเดอร์
xml_files = glob.glob(os.path.join(xml_folder, "*.xml"))

all_rows = []
seq = 1  # ลำดับรวมทุกไฟล์

for xml_file in xml_files:
    tree = ET.parse(xml_file)
    root = tree.getroot()
    
    shipment = root.find("Body/Shipment")
    shipment_number = shipment.findtext("ShipmentNumber")
    
    for leg in shipment.find("LegCollection").findall("Leg"):
        all_rows.append({
            "ลำดับ": seq,
            "ShipmentNumber": shipment_number,
            "LegOrder": leg.findtext("LegOrder"),
            "ConsolNumber": leg.findtext("ConsolNumber"),
            "ETD": leg.findtext("ETD"),
            "ETA": leg.findtext("ETA"),
            "ContainerNumber": leg.findtext("ContainerNumber"),
            "DepartureVoyage": leg.findtext("DepartureVoyage"),
            "PortOfLoading": leg.findtext("PortOfLoading"),
            "PortOfDischarge": leg.findtext("PortOfDischarge"),
        })
        seq += 1

# สร้าง DataFrame และเก็บไว้ในตัวแปร Python
df_shipments = pd.DataFrame(all_rows)

# โฟลเดอร์ที่ต้องการเซฟ CSV
output_folder = r"D:\Intern_workshop\Python\OutPut_XML"

# ตั้งชื่อไฟล์ CSV พร้อม path
output_csv = os.path.join(output_folder, "shipment_leg_level.csv")

# เซฟ CSV
df_shipments.to_csv(output_csv, index=False, encoding="utf-8-sig")

print(f"รวมข้อมูลจาก {len(xml_files)} ไฟล์ เป็น {len(df_shipments)} แถว")
print(f"CSV ถูกเซฟไว้ที่ '{output_csv}'")
