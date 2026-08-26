import tkinter as tk 
from tkcalendar import DateEntry
from report import generate_pdf
from datetime import datetime 

def clear_form():
    """Resets dates to today and clears all Entry & Text input fields."""
    period_from.set_date(datetime.now())
    period_to.set_date(datetime.now())
    house_no.delete(0, 'end')
    tenant_name.delete(0, 'end')
    rental_fee.delete(0, 'end')
    prev_hydro.delete(0, 'end')
    curr_hydro.delete(0, 'end')
    prev_elec.delete(0, 'end')
    curr_elec.delete(0, 'end')
    other_fee.delete(0, 'end')
    text_in.delete('1.0', 'end')


def manage():
    period_val = f"{period_from.get()} - {period_to.get()}"
    house = house_no.get()
    tenant = tenant_name.get()
    rental = rental_fee.get() or "0"
    prev_hyd = prev_hydro.get() or "0"
    curr_hyd = curr_hydro.get() or "0"
    prev_e = prev_elec.get() or "0"
    curr_e = curr_elec.get() or "0"
    other_val = other_fee.get() if other_fee.get() else "0"
    remark = text_in.get("1.0", "end-1c")

    used_hydro, fee_hydro = hydro(curr_hyd, prev_hyd)
    used_elec, fee_elec = electric(curr_e, prev_e)
    total_fee = total_cal(rental, fee_hydro, fee_elec, other_val)

    save_file = generate_pdf(period_val, house, tenant, rental, 
                             used_hydro, fee_hydro, used_elec, fee_elec, 
                             other_val, total_fee, remark)


def hydro(curr, prev):
    used = float(curr) - float(prev)
    fee = 20  # Fixed fee
    return used, fee


def electric(curr, prev):
    used = float(curr) - float(prev)
    fee = used * 7  # 7 per unit
    return used, fee


def total_cal(rental_fee, fee_hydro, fee_elec, other_fee):
    total = float(rental_fee or 0) + float(fee_hydro or 0) + float(fee_elec or 0) + float(other_fee or 0)
    return total


root = tk.Tk()
root.title("Rent Program")
root.geometry("900x750")

# Form Labels
tk.Label(root, text="Period(รอบบิล จาก-ถึง)").grid(row=0, column=0, padx=10, pady=10)
tk.Label(root, text="House No.(หมายเลขบ้าน)").grid(row=1, column=0, padx=10, pady=10)
tk.Label(root, text="Tenant Name(ชื้อและนามสกุล ผู้เช่า)").grid(row=2, column=0, padx=10, pady=10)
tk.Label(root, text="Rental Fee(ค่าเช่า)").grid(row=3, column=0, padx=10, pady=10)
tk.Label(root, text="previous hydro unit").grid(row=4, column=0, padx=10, pady=10)
tk.Label(root, text="current hydro unit").grid(row=4, column=2, padx=10, pady=10)
tk.Label(root, text="previous electric unit").grid(row=5, column=0, padx=10, pady=10)
tk.Label(root, text="current electric unit").grid(row=5, column=2, padx=10, pady=10)
tk.Label(root, text="other fee").grid(row=6, column=0, padx=10, pady=10)
tk.Label(root, text="remark").grid(row=7, column=0, padx=10, pady=10)

# Entry & Date Widgets
period_from = DateEntry(
    root, 
    width=12, 
    date_pattern='yyyy-mm-dd', 
    background='darkblue', 
    foreground='white',
    showweeknumbers=False,
)
period_to = DateEntry(
    root, 
    width=12, 
    date_pattern='yyyy-mm-dd', 
    background='darkblue', 
    foreground='white',
    showweeknumbers=False,
)
house_no = tk.Entry(root)
tenant_name = tk.Entry(root)
rental_fee = tk.Entry(root)
prev_hydro = tk.Entry(root)
curr_hydro = tk.Entry(root)
prev_elec = tk.Entry(root)
curr_elec = tk.Entry(root)
other_fee = tk.Entry(root)

# Layout Entry Widgets
period_from.grid(row=0, column=1, padx=5, pady=10)
tk.Label(root, text="ถึง").grid(row=0, column=2, padx=2, pady=10)
period_to.grid(row=0, column=3, padx=5, pady=10)

house_no.grid(row=1, column=1, padx=10, pady=10)
tenant_name.grid(row=2, column=1, padx=10, pady=10)
rental_fee.grid(row=3, column=1, padx=10, pady=10)
prev_hydro.grid(row=4, column=1, padx=10, pady=10)
curr_hydro.grid(row=4, column=3, padx=10, pady=10)
prev_elec.grid(row=5, column=1, padx=10, pady=10)
curr_elec.grid(row=5, column=3, padx=10, pady=10)
other_fee.grid(row=6, column=1, padx=10, pady=10)

# Text Widget for Remark
text_in = tk.Text(root, height=10, width=60)
text_in.grid(row=7, column=1, columnspan=3, padx=10, pady=10)

# Generate Button
btn = tk.Button(root, text="Generate", command=manage)
btn.grid(row=8, column=0, columnspan=2, padx=10, pady=10)
btn = tk.Button(root, text="Clear", command=clear_form)
btn.grid(row=8, column=3, columnspan=2, padx=10, pady=10)

root.mainloop()
