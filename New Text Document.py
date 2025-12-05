import tkinter as tk
from tkinter import messagebox
import heapq

# قائمة الطلبات
order_list = []

def push_order():
    client = entry_name.get().strip()
    t = entry_time.get().strip()

    if not client:
        messagebox.showerror("خطأ", "اكتب اسم العميل")
        return

    try:
        prep_time = int(t)
    except:
        messagebox.showerror("خطأ", "الوقت لازم يكون رقم")
        return

    urgent = urgent_flag.get()
    oid = len(order_list) + 1

    order_list.append({
        "oid": oid,
        "client": client,
        "t": prep_time,
        "u": urgent
    })

    entry_name.delete(0, tk.END)
    entry_time.delete(0, tk.END)
    messagebox.showinfo("تم", "تم تسجيل الطلب")

def view_urgent():
    box.delete(1.0, tk.END)
    pq = []

    for o in order_list:
        if o["u"]:
            heapq.heappush(pq, (o["t"], o))

    if not pq:
        box.insert(tk.END, "لا يوجد طلبات عاجلة\n")
        return

    box.insert(tk.END, "الطلبات العاجلة:\n\n")
    while pq:
        time_val, o = heapq.heappop(pq)
        box.insert(tk.END, f"طلب {o['oid']} - {o['client']} : {time_val} دقيقة\n")

def sort_orders():
    # insertion sort يدوي
    for i in range(1, len(order_list)):
        key = order_list[i]
        j = i - 1
        while j >= 0 and order_list[j]["t"] > key["t"]:
            order_list[j+1] = order_list[j]
            j -= 1
        order_list[j+1] = key

def view_all():
    sort_orders()
    box.delete(1.0, tk.END)
    box.insert(tk.END, "جميع الطلبات حسب الوقت:\n\n")
    for o in order_list:
        st = "عاجل" if o["u"] else "عادي"
        box.insert(tk.END, f"طلب {o['oid']} - {o['client']} : {o['t']} دقيقة ({st})\n")

# الواجهة
root = tk.Tk()
root.title("إدارة طلبات الكافيه")
root.geometry("520x520")

tk.Label(root, text="اسم العميل").pack(pady=3)
entry_name = tk.Entry(root)
entry_name.pack(pady=3)

tk.Label(root, text="وقت التحضير (دقيقة)").pack(pady=3)
entry_time = tk.Entry(root)
entry_time.pack(pady=3)

urgent_flag = tk.BooleanVar()
tk.Checkbutton(root, text="عاجل", variable=urgent_flag).pack(pady=3)

tk.Button(root, text="إضافة", command=push_order).pack(pady=6)
tk.Button(root, text="عرض العاجل", command=view_urgent).pack(pady=4)
tk.Button(root, text="عرض الكل", command=view_all).pack(pady=4)

box = tk.Text(root, width=60, height=17)
box.pack(pady=10)

root.mainloop()
