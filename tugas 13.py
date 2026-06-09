import tkinter as tk
from tkinter import ttk, messagebox

# ═══════════════════════════════════════════
# 1. DATA STORAGE
# ═══════════════════════════════════════════
data_supplier = []

# ═══════════════════════════════════════════
# 2. FUNGSI CRUD
# ═══════════════════════════════════════════
def simpan():
    id_val       = entry_id.get().strip()
    nama_val     = entry_nama.get().strip()
    telp_val     = entry_telp.get().strip()
    email_val    = entry_email.get().strip()
    alamat_val   = entry_alamat.get().strip()
    pic_val      = entry_pic.get().strip()
    kategori_val = combo_kategori.get()
    status_val   = combo_status.get()

    # Validasi
    if not id_val:
        messagebox.showwarning("Peringatan", "ID Supplier tidak boleh kosong!")
        return
    if not nama_val:
        messagebox.showwarning("Peringatan", "Nama Supplier tidak boleh kosong!")
        return
    if not telp_val:
        messagebox.showwarning("Peringatan", "No. Telepon tidak boleh kosong!")
        return

    # Cek duplikat ID
    for item in data_supplier:
        if item['id_supplier'] == id_val:
            messagebox.showerror("Error", f"ID '{id_val}' sudah ada!\nGunakan tombol Update.")
            return

    data_supplier.append({
        'id_supplier': id_val,
        'nama'       : nama_val,
        'telepon'    : telp_val,
        'email'      : email_val,
        'alamat'     : alamat_val,
        'pic'        : pic_val,
        'kategori'   : kategori_val,
        'status'     : status_val,
    })

    tampilkan_tabel()
    reset_form()
    label_pesan.config(text=f"✅ Supplier '{nama_val}' berhasil disimpan!", foreground="#16a34a")


def update():
    id_val = entry_id.get().strip()
    if not id_val:
        messagebox.showwarning("Peringatan", "Masukkan ID Supplier yang ingin diupdate!")
        return

    for item in data_supplier:
        if item['id_supplier'] == id_val:
            nama_val = entry_nama.get().strip()
            telp_val = entry_telp.get().strip()
            if not nama_val:
                messagebox.showwarning("Peringatan", "Nama Supplier tidak boleh kosong!")
                return
            if not telp_val:
                messagebox.showwarning("Peringatan", "No. Telepon tidak boleh kosong!")
                return
            item['nama']     = nama_val
            item['telepon']  = telp_val
            item['email']    = entry_email.get().strip()
            item['alamat']   = entry_alamat.get().strip()
            item['pic']      = entry_pic.get().strip()
            item['kategori'] = combo_kategori.get()
            item['status']   = combo_status.get()
            tampilkan_tabel()
            reset_form()
            label_pesan.config(text=f"✅ Supplier ID '{id_val}' berhasil diupdate!", foreground="#2563eb")
            return

    messagebox.showerror("Error", f"ID '{id_val}' tidak ditemukan!")


def delete():
    global data_supplier
    id_val = entry_id.get().strip()
    if not id_val:
        messagebox.showwarning("Peringatan", "Masukkan ID Supplier yang ingin dihapus!")
        return

    konfirmasi = messagebox.askyesno("Konfirmasi", f"Yakin ingin menghapus ID '{id_val}'?")
    if not konfirmasi:
        return

    sebelum      = len(data_supplier)
    data_supplier = [x for x in data_supplier if x['id_supplier'] != id_val]

    if len(data_supplier) < sebelum:
        tampilkan_tabel()
        reset_form()
        label_pesan.config(text=f"🗑️ Supplier ID '{id_val}' berhasil dihapus!", foreground="#dc2626")
    else:
        messagebox.showerror("Error", f"ID '{id_val}' tidak ditemukan!")


def reset_form():
    entry_id.delete(0, tk.END)
    entry_nama.delete(0, tk.END)
    entry_telp.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_alamat.delete(0, tk.END)
    entry_pic.delete(0, tk.END)
    combo_kategori.set("Umum")
    combo_status.set("Aktif")
    label_pesan.config(text="")


def tampilkan_tabel():
    for row in tree.get_children():
        tree.delete(row)

    total_aktif    = 0
    total_nonaktif = 0

    for i, item in enumerate(data_supplier):
        tag = 'genap' if i % 2 == 0 else 'ganjil'
        tree.insert('', tk.END, values=(
            item['id_supplier'],
            item['nama'],
            item['telepon'],
            item['email'],
            item['pic'],
            item['kategori'],
            item['status'],
        ), tags=(tag,))
        if item['status'] == 'Aktif':
            total_aktif += 1
        else:
            total_nonaktif += 1

    label_info.config(
        text=f"🏭 {len(data_supplier)} supplier   |   "
             f"✅ Aktif: {total_aktif}   |   "
             f"🚫 Non-Aktif: {total_nonaktif}"
    )


def isi_form_dari_tabel(event):
    """Klik baris tabel → isi otomatis ke form"""
    selected = tree.focus()
    if not selected:
        return
    values = tree.item(selected, 'values')
    if not values:
        return

    # Ambil alamat dari data_supplier langsung (tidak tampil di tabel)
    id_cari = values[0]
    alamat_val = ""
    for item in data_supplier:
        if item['id_supplier'] == id_cari:
            alamat_val = item['alamat']
            break

    reset_form()
    entry_id.insert(0, values[0])
    entry_nama.insert(0, values[1])
    entry_telp.insert(0, values[2])
    entry_email.insert(0, values[3])
    entry_alamat.insert(0, alamat_val)
    entry_pic.insert(0, values[4])
    combo_kategori.set(values[5])
    combo_status.set(values[6])
    label_pesan.config(text=f"📝 Data ID '{values[0]}' dimuat ke form.", foreground="#7c3aed")


# ═══════════════════════════════════════════
# 3. BUAT WINDOW UTAMA
# ═══════════════════════════════════════════
root = tk.Tk()
root.title("🏭 Sistem Manajemen Supplier")
root.geometry("980x640")
root.configure(bg="#0f172a")
root.resizable(True, True)

# ── Style ttk ──────────────────────────────
style = ttk.Style()
style.theme_use('clam')

style.configure('TLabel',      background='#0f172a', foreground='#cbd5e1', font=('Segoe UI', 10))
style.configure('TEntry',      fieldbackground='#1e293b', foreground='#f1f5f9', font=('Segoe UI', 10))
style.configure('TCombobox',   fieldbackground='#1e293b', foreground='#f1f5f9', font=('Segoe UI', 10))
style.configure('TFrame',      background='#0f172a')
style.configure('TLabelframe', background='#0f172a', foreground='#38bdf8')
style.configure('TLabelframe.Label', background='#0f172a', foreground='#38bdf8',
                font=('Segoe UI', 10, 'bold'))

style.configure('Treeview',
    background='#0f172a', foreground='#cbd5e1',
    rowheight=28, fieldbackground='#0f172a',
    font=('Segoe UI', 10)
)
style.configure('Treeview.Heading',
    background='#1e3a5f', foreground='#38bdf8',
    font=('Segoe UI', 10, 'bold'), relief='flat'
)
style.map('Treeview', background=[('selected', '#1e40af')])

# ── Tombol custom ──────────────────────────
def buat_tombol(parent, text, command, color, hover_color):
    btn = tk.Button(
        parent, text=text, command=command,
        bg=color, fg='white', relief='flat',
        font=('Segoe UI', 10, 'bold'),
        padx=14, pady=6, cursor='hand2',
        activebackground=hover_color, activeforeground='white',
        bd=0
    )
    btn.bind("<Enter>", lambda e: btn.config(bg=hover_color))
    btn.bind("<Leave>", lambda e: btn.config(bg=color))
    return btn

# ═══════════════════════════════════════════
# 4. LAYOUT — FRAME KIRI (Form)
# ═══════════════════════════════════════════
frame_kiri = ttk.LabelFrame(root, text="  📋 Form Input Supplier  ", padding=(16, 12))
frame_kiri.grid(row=0, column=0, padx=(14, 7), pady=14, sticky='nsew')

lbl_style = {'background': '#0f172a', 'foreground': '#94a3b8',
             'font': ('Segoe UI', 10), 'anchor': 'w'}
ent_style = {'bg': '#1e293b', 'fg': '#f1f5f9', 'font': ('Segoe UI', 10),
             'relief': 'flat', 'bd': 0, 'insertbackground': 'white'}

# ID Supplier
tk.Label(frame_kiri, text="ID Supplier:", **lbl_style).grid(row=0, column=0, sticky='w', pady=(8, 2))
entry_id = tk.Entry(frame_kiri, width=33, **ent_style)
entry_id.grid(row=1, column=0, sticky='ew', pady=(0, 2), ipady=5)

# Nama Supplier
tk.Label(frame_kiri, text="Nama Supplier:", **lbl_style).grid(row=2, column=0, sticky='w', pady=(8, 2))
entry_nama = tk.Entry(frame_kiri, width=33, **ent_style)
entry_nama.grid(row=3, column=0, sticky='ew', pady=(0, 2), ipady=5)

# No. Telepon
tk.Label(frame_kiri, text="No. Telepon:", **lbl_style).grid(row=4, column=0, sticky='w', pady=(8, 2))
entry_telp = tk.Entry(frame_kiri, width=33, **ent_style)
entry_telp.grid(row=5, column=0, sticky='ew', pady=(0, 2), ipady=5)

# Email
tk.Label(frame_kiri, text="Email:", **lbl_style).grid(row=6, column=0, sticky='w', pady=(8, 2))
entry_email = tk.Entry(frame_kiri, width=33, **ent_style)
entry_email.grid(row=7, column=0, sticky='ew', pady=(0, 2), ipady=5)

# Alamat
tk.Label(frame_kiri, text="Alamat:", **lbl_style).grid(row=8, column=0, sticky='w', pady=(8, 2))
entry_alamat = tk.Entry(frame_kiri, width=33, **ent_style)
entry_alamat.grid(row=9, column=0, sticky='ew', pady=(0, 2), ipady=5)

# Nama Kontak PIC
tk.Label(frame_kiri, text="Nama Kontak PIC:", **lbl_style).grid(row=10, column=0, sticky='w', pady=(8, 2))
entry_pic = tk.Entry(frame_kiri, width=33, **ent_style)
entry_pic.grid(row=11, column=0, sticky='ew', pady=(0, 2), ipady=5)

# Kategori Suplai (Dropdown)
tk.Label(frame_kiri, text="Kategori Suplai:", **lbl_style).grid(row=12, column=0, sticky='w', pady=(8, 2))
combo_kategori = ttk.Combobox(
    frame_kiri,
    values=['Makanan', 'Minuman', 'Elektronik', 'Kebersihan', 'Umum', 'Lainnya'],
    state='readonly', width=30, font=('Segoe UI', 10)
)
combo_kategori.set('Umum')
combo_kategori.grid(row=13, column=0, sticky='ew', pady=(0, 2))

# Status (Dropdown)
tk.Label(frame_kiri, text="Status:", **lbl_style).grid(row=14, column=0, sticky='w', pady=(8, 2))
combo_status = ttk.Combobox(
    frame_kiri,
    values=['Aktif', 'Tidak Aktif', 'Blacklist'],
    state='readonly', width=30, font=('Segoe UI', 10)
)
combo_status.set('Aktif')
combo_status.grid(row=15, column=0, sticky='ew', pady=(0, 2))

# Tombol CRUD
frame_tombol = tk.Frame(frame_kiri, bg='#0f172a')
frame_tombol.grid(row=17, column=0, sticky='ew', pady=(16, 4))

buat_tombol(frame_tombol, "💾 Simpan", simpan,     "#1d4ed8", "#1e40af").pack(side='left', padx=(0, 6))
buat_tombol(frame_tombol, "✏️ Update", update,     "#d97706", "#b45309").pack(side='left', padx=(0, 6))
buat_tombol(frame_tombol, "🗑️ Delete", delete,     "#b91c1c", "#991b1b").pack(side='left', padx=(0, 6))
buat_tombol(frame_tombol, "🔄 Reset",  reset_form, "#374151", "#4b5563").pack(side='left')

# Label pesan
label_pesan = tk.Label(frame_kiri, text="", bg='#0f172a', font=('Segoe UI', 10, 'bold'), anchor='w')
label_pesan.grid(row=18, column=0, sticky='w', pady=(8, 0))

# ═══════════════════════════════════════════
# 5. LAYOUT — FRAME KANAN (Report Table)
# ═══════════════════════════════════════════
frame_kanan = ttk.LabelFrame(root, text="  📊 Data Supplier (Report Window)  ", padding=(12, 10))
frame_kanan.grid(row=0, column=1, padx=(7, 14), pady=14, sticky='nsew')

# Info ringkasan
label_info = tk.Label(
    frame_kanan,
    text="🏭 0 supplier   |   ✅ Aktif: 0   |   🚫 Non-Aktif: 0",
    bg='#1e3a5f', fg='#93c5fd',
    font=('Segoe UI', 9), anchor='w', padx=10, pady=6
)
label_info.pack(fill='x', pady=(0, 8))

# Treeview (tabel)
cols = ('ID Supplier', 'Nama', 'Telepon', 'Email', 'PIC', 'Kategori', 'Status')
tree = ttk.Treeview(frame_kanan, columns=cols, show='headings', height=16)

col_widths = [90, 140, 110, 150, 120, 90, 80]
for col, width in zip(cols, col_widths):
    tree.heading(col, text=col)
    tree.column(col,  width=width, anchor='center')

tree.tag_configure('genap',  background='#0f172a')
tree.tag_configure('ganjil', background='#1e293b')

scrollbar = ttk.Scrollbar(frame_kanan, orient='vertical', command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side='left', fill='both', expand=True)
scrollbar.pack(side='right', fill='y')

# Klik baris tabel → isi form otomatis
tree.bind('<ButtonRelease-1>', isi_form_dari_tabel)

# Hint
tk.Label(
    frame_kanan,
    text="💡 Klik baris tabel untuk mengisi form otomatis",
    bg='#0f172a', fg='#475569', font=('Segoe UI', 9, 'italic')
).pack(pady=(6, 0))

# ═══════════════════════════════════════════
# 6. GRID CONFIG & JALANKAN
# ═══════════════════════════════════════════
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=2)
root.grid_rowconfigure(0, weight=1)

root.mainloop()
