import os
from datetime import datetime
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors

def get_thai_font():
    """finds and registers a Thai font available on macOS"""
    font_candidates = [
        "/Library/Fonts/Arial Unicode.ttf",
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
        "/System/Libraty/Fonts/Supplemental/Tahoma,ttf",
        "/System/Library/Fonts/Supplemental/Sarabun-Regular.ttf",
        "/System/Library/Fonts/Supplemental/Sarabun-Medium.ttf",
        "/System/Library/Fonts/Supplemental/Sarabun-SemiBold.ttf",
        "/System/Library/Fonts/Supplemental/Sarabun-Bold.ttf",
    ]

    for path in font_candidates:
        if os.path.exists(path):
            pdfmetrics.registerFont(TTFont('ThaiFont', path))
            return 'ThaiFont'
    return 'Helvetica'

def get_next_invoice_info(prefix="invoice_", extension=".pdf"):
    """Generates file name and invoice number like INV-1, INV-2..."""
    i = 1
    while os.path.exists(f"{prefix}{i}{extension}"):
        i += 1
    filename = f"{prefix}{i}{extension}"
    inv_number = f"INV-{i}"
    return inv_number, filename


def generate_pdf(period_val, house_val, tenant_val, rental_val, used_h, fee_h, used_e, fee_e, other_val, total_val, remark_val):
    font_name = get_thai_font()
    inv_number, out_filename = get_next_invoice_info("invoice_")
    issue_date = datetime.now().strftime("%d/%m/%Y")

    c = canvas.Canvas(out_filename, pagesize=A4)

    # 1. Main Title & Address
    c.setFont(font_name, 20)
    c.drawString(180, 810, 'ใบแจ้งค่าเช่า / Rental Invoice')
    c.setFont(font_name, 6.5)
    c.drawString(50, 792, f'ที่อยู่ / Address : Chalong53 House 1/53, Soi Chaofah5, Chaofah rd., Chalong, Mueang Phuket 83130')

    # 2. Invoice Meta Details (Top-Right)
    c.setFont(font_name, 10)
    c.drawString(330, 770, f"เลขที่ / Invoice No : {inv_number}")
    c.drawString(330, 755, f"วันที่ / Issue Date : {issue_date}")
    c.drawString(330, 740, f"รอบเดือน / Period  : {period_val}")

    # 3. Tenant Details (Top-Left)
    c.setFont(font_name, 11)
    c.drawString(50, 770, f'หมายเลขบ้าน / House No : {house_val}')
    c.drawString(50, 750, f'ชื่อและนามสกุลผู้เช่า / Tenant : {tenant_val}')

    # Divider Line
    c.line(50, 725, 545, 725)

    # 4. Table Data
    table_data = [
        ["รายการ (Description)", "จำนวน (Usage)", "ราคา/หน่วย (Rate)", "จำนวนเงิน (Amount)"],
        ["ค่าเช่า (Rental Fee)", "-", "-", f"{float(rental_val or 0):,.2f} THB(บาท)"],
        ["ค่าน้ำ (Hydro Fee)", f"{used_h} unit(ยูนิต)", "20 THB(บาท)", f"{float(fee_h or 0):,.2f} THB(บาท)"],
        ["ค่าไฟ (Electric Fee)", f"{used_e} unit(ยูนิต)", "7 THB(บาท)", f"{float(fee_e or 0):,.2f} THB(บาท)"],
        ["อื่นๆ (Other Fee)", "-", "-", f"{float(other_val or 0):,.2f} THB(บาท)"],
        ["ยอดรวม (Total Amount)", "", "", f"{float(total_val or 0):,.2f} THB(บาท)"]
    ]

    table = Table(table_data, colWidths=[160, 90, 110, 135])
    table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), font_name),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D0D0D0')),
        ('ALIGN', (1, 0), (2, -1), 'CENTER'),
        ('ALIGN', (3, 0), (3, -1), 'RIGHT'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('SPAN', (0, 5), (2, 5)),  # Merge first 3 columns for Total row
        ('FONTSIZE', (0, 5), (-1, 5), 11),
    ]))

    # Draw Table
    table.wrapOn(c, 500, 400)
    table.drawOn(c, 50, 520)

    # 5. Remarks & Contact Info below table
    display_remark = remark_val.strip() if (remark_val and remark_val.strip()) else "-"
    c.setFont(font_name, 10)
    c.drawString(50, 480, f"หมายเหตุ (Remark): {display_remark}")

    c.save()
    print(f"✅ Invoice PDF created: {out_filename} ({inv_number})")
    return out_filename    
