import tkinter as tk
from tkinter import ttk, messagebox

# ═══════════════════════════════════════════
# 1. DATA STORAGE
# ═══════════════════════════════════════════
data_barang    = []
data_customer  = []
data_supplier  = []

# ═══════════════════════════════════════════
# 2. HELPER — tombol custom
# ═══════════════════════════════════════════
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
# 3. ── TAB BARANG ──────────────────────────
# ═══════════════════════════════════════════
def build_tab_barang(parent):
    lbl_style = {'background': '#0f172a', 'foreground': '#94a3b8',
                 'font': ('Segoe UI', 10), 'anchor': 'w'}
    ent_style = {'bg': '#1e293b', 'fg': '#f1f5f9', 'font': ('Segoe UI', 10),
                 'relief': 'flat', 'bd': 0, 'insertbackground': 'white'}

    # ── Form (kiri) ────────────────────────
    frame_kiri = ttk.LabelFrame(parent, text="  📋 Form Input Barang  ", padding=(16, 12))
    frame_kiri.grid(row=0, column=0, padx=(14, 7), pady=14, sticky='nsew')

    tk.Label(frame_kiri, text="ID Barang:",    **lbl_style).grid(row=0,  column=0, sticky='w', pady=(8,2))
    e_id    = tk.Entry(frame_kiri, width=33, **ent_style); e_id.grid(row=1,  column=0, sticky='ew', pady=(0,2), ipady=5)

    tk.Label(frame_kiri, text="Nama Barang:", **lbl_style).grid(row=2,  column=0, sticky='w', pady=(8,2))
    e_nama  = tk.Entry(frame_kiri, width=33, **ent_style); e_nama.grid(row=3,  column=0, sticky='ew', pady=(0,2), ipady=5)

    tk.Label(frame_kiri, text="Jenis Barang:", **lbl_style).grid(row=4, column=0, sticky='w', pady=(8,2))
    cb_jenis = ttk.Combobox(frame_kiri,
                            values=['Makanan','Minuman','Elektronik','Kebersihan','Lainnya'],
                            state='readonly', width=30, font=('Segoe UI', 10))
    cb_jenis.set('Makanan')
    cb_jenis.grid(row=5, column=0, sticky='ew', pady=(0,2))

    tk.Label(frame_kiri, text="Harga (Rp):", **lbl_style).grid(row=6,  column=0, sticky='w', pady=(8,2))
    e_harga = tk.Entry(frame_kiri, width=33, **ent_style); e_harga.grid(row=7,  column=0, sticky='ew', pady=(0,2), ipady=5)

    tk.Label(frame_kiri, text="Quantity:",   **lbl_style).grid(row=8,  column=0, sticky='w', pady=(8,2))
    e_qty   = tk.Entry(frame_kiri, width=33, **ent_style); e_qty.grid(row=9,   column=0, sticky='ew', pady=(0,2), ipady=5)
    e_qty.insert(0, "1")

    lbl_pesan = tk.Label(frame_kiri, text="", bg='#0f172a', font=('Segoe UI', 10, 'bold'), anchor='w')
    lbl_pesan.grid(row=12, column=0, sticky='w', pady=(8,0))

    # ── Tabel (kanan) ──────────────────────
    frame_kanan = ttk.LabelFrame(parent, text="  📊 Data Barang (Report Window)  ", padding=(12, 10))
    frame_kanan.grid(row=0, column=1, padx=(7, 14), pady=14, sticky='nsew')

    lbl_info = tk.Label(
        frame_kanan,
        text="📦 0 jenis barang   |   📊 Total stok: 0 pcs   |   💰 Total nilai: Rp 0",
        bg='#1e3a5f', fg='#93c5fd', font=('Segoe UI', 9), anchor='w', padx=10, pady=6
    )
    lbl_info.pack(fill='x', pady=(0,8))

    cols = ('ID Barang','Nama Barang','Jenis','Harga','Qty')
    tree = ttk.Treeview(frame_kanan, columns=cols, show='headings', height=16)
    for col, w in zip(cols, [90,160,110,120,70]):
        tree.heading(col, text=col)
        tree.column(col, width=w, anchor='center')
    tree.tag_configure('genap',  background='#0f172a')
    tree.tag_configure('ganjil', background='#1e293b')

    sb = ttk.Scrollbar(frame_kanan, orient='vertical', command=tree.yview)
    tree.configure(yscrollcommand=sb.set)
    tree.pack(side='left', fill='both', expand=True)
    sb.pack(side='right', fill='y')

    tk.Label(frame_kanan, text="💡 Klik baris tabel untuk mengisi form otomatis",
             bg='#0f172a', fg='#475569', font=('Segoe UI', 9, 'italic')).pack(pady=(6,0))

    # ── Fungsi lokal ───────────────────────
    def tampilkan():
        for r in tree.get_children(): tree.delete(r)
        total_stok = total_nilai = 0
        for i, item in enumerate(data_barang):
            tag = 'genap' if i%2==0 else 'ganjil'
            tree.insert('', tk.END, values=(
                item['id_barang'], item['nama_barang'], item['jenis'],
                f"Rp {item['harga']:,}", item['quantity']
            ), tags=(tag,))
            total_stok  += item['quantity']
            total_nilai += item['harga'] * item['quantity']
        lbl_info.config(
            text=f"📦 {len(data_barang)} jenis barang   |   "
                 f"📊 Total stok: {total_stok:,} pcs   |   "
                 f"💰 Total nilai: Rp {total_nilai:,}"
        )

    def reset():
        e_id.delete(0, tk.END); e_nama.delete(0, tk.END)
        cb_jenis.set('Makanan')
        e_harga.delete(0, tk.END)
        e_qty.delete(0, tk.END); e_qty.insert(0, "1")
        lbl_pesan.config(text="")

    def simpan():
        id_v = e_id.get().strip(); nama_v = e_nama.get().strip()
        harga_v = e_harga.get().strip(); qty_v = e_qty.get().strip()
        if not id_v:   messagebox.showwarning("Peringatan","ID Barang tidak boleh kosong!"); return
        if not nama_v: messagebox.showwarning("Peringatan","Nama Barang tidak boleh kosong!"); return
        if not harga_v.isdigit() or int(harga_v)<=0:
            messagebox.showwarning("Peringatan","Harga harus angka dan lebih dari 0!"); return
        if not qty_v.isdigit() or int(qty_v)<=0:
            messagebox.showwarning("Peringatan","Quantity harus angka dan lebih dari 0!"); return
        for item in data_barang:
            if item['id_barang']==id_v:
                messagebox.showerror("Error",f"ID '{id_v}' sudah ada!\nGunakan tombol Update."); return
        data_barang.append({'id_barang':id_v,'nama_barang':nama_v,'jenis':cb_jenis.get(),
                            'harga':int(harga_v),'quantity':int(qty_v)})
        tampilkan(); reset()
        lbl_pesan.config(text=f"✅ Barang '{nama_v}' berhasil disimpan!", foreground="#16a34a")

    def update():
        id_v = e_id.get().strip()
        if not id_v: messagebox.showwarning("Peringatan","Masukkan ID yang ingin diupdate!"); return
        for item in data_barang:
            if item['id_barang']==id_v:
                harga_v=e_harga.get().strip(); qty_v=e_qty.get().strip()
                if not harga_v.isdigit() or int(harga_v)<=0:
                    messagebox.showwarning("Peringatan","Harga harus angka dan lebih dari 0!"); return
                if not qty_v.isdigit() or int(qty_v)<=0:
                    messagebox.showwarning("Peringatan","Quantity harus angka dan lebih dari 0!"); return
                item['nama_barang']=e_nama.get().strip(); item['jenis']=cb_jenis.get()
                item['harga']=int(harga_v); item['quantity']=int(qty_v)
                tampilkan(); reset()
                lbl_pesan.config(text=f"✅ Barang ID '{id_v}' berhasil diupdate!", foreground="#2563eb"); return
        messagebox.showerror("Error",f"ID '{id_v}' tidak ditemukan!")

    def delete():
        global data_barang
        id_v = e_id.get().strip()
        if not id_v: messagebox.showwarning("Peringatan","Masukkan ID yang ingin dihapus!"); return
        if not messagebox.askyesno("Konfirmasi",f"Yakin ingin menghapus ID '{id_v}'?"): return
        sblm = len(data_barang)
        data_barang = [x for x in data_barang if x['id_barang']!=id_v]
        if len(data_barang)<sblm:
            tampilkan(); reset()
            lbl_pesan.config(text=f"🗑️ Barang ID '{id_v}' berhasil dihapus!", foreground="#dc2626")
        else:
            messagebox.showerror("Error",f"ID '{id_v}' tidak ditemukan!")

    def isi_form(event):
        sel = tree.focus()
        if not sel: return
        vals = tree.item(sel,'values')
        if not vals: return
        reset()
        e_id.insert(0,vals[0]); e_nama.insert(0,vals[1]); cb_jenis.set(vals[2])
        e_harga.insert(0, vals[3].replace("Rp ","").replace(",",""))
        e_qty.delete(0,tk.END); e_qty.insert(0,vals[4])
        lbl_pesan.config(text=f"📝 Data ID '{vals[0]}' dimuat ke form.", foreground="#7c3aed")

    tree.bind('<ButtonRelease-1>', isi_form)

    frame_tombol = tk.Frame(frame_kiri, bg='#0f172a')
    frame_tombol.grid(row=11, column=0, sticky='ew', pady=(16,4))
    buat_tombol(frame_tombol,"💾 Simpan", simpan,  "#1d4ed8","#1e40af").pack(side='left',padx=(0,6))
    buat_tombol(frame_tombol,"✏️ Update", update,  "#d97706","#b45309").pack(side='left',padx=(0,6))
    buat_tombol(frame_tombol,"🗑️ Delete", delete,  "#b91c1c","#991b1b").pack(side='left',padx=(0,6))
    buat_tombol(frame_tombol,"🔄 Reset",  reset,   "#374151","#4b5563").pack(side='left')

    parent.grid_columnconfigure(0, weight=1)
    parent.grid_columnconfigure(1, weight=2)
    parent.grid_rowconfigure(0, weight=1)


# ═══════════════════════════════════════════
# 4. ── TAB CUSTOMER ────────────────────────
# ═══════════════════════════════════════════
def build_tab_customer(parent):
    lbl_style = {'background':'#0f172a','foreground':'#94a3b8','font':('Segoe UI',10),'anchor':'w'}
    ent_style = {'bg':'#1e293b','fg':'#f1f5f9','font':('Segoe UI',10),'relief':'flat','bd':0,'insertbackground':'white'}

    frame_kiri = ttk.LabelFrame(parent, text="  👤 Form Input Customer  ", padding=(16,12))
    frame_kiri.grid(row=0, column=0, padx=(14,7), pady=14, sticky='nsew')

    fields_cust = [
        ("ID Customer:", 'e_id'),
        ("Nama Customer:", 'e_nama'),
        ("No. Telepon:", 'e_telp'),
        ("Email:", 'e_email'),
        ("Alamat:", 'e_alamat'),
    ]
    widgets = {}
    for i,(lbl,key) in enumerate(fields_cust):
        tk.Label(frame_kiri, text=lbl, **lbl_style).grid(row=i*2, column=0, sticky='w', pady=(8,2))
        e = tk.Entry(frame_kiri, width=33, **ent_style)
        e.grid(row=i*2+1, column=0, sticky='ew', pady=(0,2), ipady=5)
        widgets[key] = e

    tk.Label(frame_kiri, text="Status:", **lbl_style).grid(row=10, column=0, sticky='w', pady=(8,2))
    cb_status = ttk.Combobox(frame_kiri, values=['Aktif','Tidak Aktif','VIP','Baru'],
                             state='readonly', width=30, font=('Segoe UI',10))
    cb_status.set('Aktif')
    cb_status.grid(row=11, column=0, sticky='ew', pady=(0,2))

    lbl_pesan = tk.Label(frame_kiri, text="", bg='#0f172a', font=('Segoe UI',10,'bold'), anchor='w')
    lbl_pesan.grid(row=14, column=0, sticky='w', pady=(8,0))

    # Tabel
    frame_kanan = ttk.LabelFrame(parent, text="  📊 Data Customer  ", padding=(12,10))
    frame_kanan.grid(row=0, column=1, padx=(7,14), pady=14, sticky='nsew')

    lbl_info = tk.Label(frame_kanan, text="👤 0 customer terdaftar",
                        bg='#1e3a5f', fg='#93c5fd', font=('Segoe UI',9), anchor='w', padx=10, pady=6)
    lbl_info.pack(fill='x', pady=(0,8))

    cols = ('ID','Nama','Telepon','Email','Alamat','Status')
    tree = ttk.Treeview(frame_kanan, columns=cols, show='headings', height=16)
    for col,w in zip(cols,[80,150,110,170,160,80]):
        tree.heading(col, text=col); tree.column(col, width=w, anchor='center')
    tree.tag_configure('genap',  background='#0f172a')
    tree.tag_configure('ganjil', background='#1e293b')
    sb = ttk.Scrollbar(frame_kanan, orient='vertical', command=tree.yview)
    tree.configure(yscrollcommand=sb.set)
    tree.pack(side='left', fill='both', expand=True)
    sb.pack(side='right', fill='y')
    tk.Label(frame_kanan, text="💡 Klik baris tabel untuk mengisi form otomatis",
             bg='#0f172a', fg='#475569', font=('Segoe UI',9,'italic')).pack(pady=(6,0))

    def tampilkan():
        for r in tree.get_children(): tree.delete(r)
        aktif = sum(1 for c in data_customer if c['status']=='Aktif')
        for i,item in enumerate(data_customer):
            tag='genap' if i%2==0 else 'ganjil'
            tree.insert('',tk.END,values=(
                item['id'],item['nama'],item['telp'],item['email'],item['alamat'],item['status']
            ),tags=(tag,))
        lbl_info.config(text=f"👤 {len(data_customer)} customer terdaftar   |   ✅ Aktif: {aktif}")

    def reset():
        for e in widgets.values(): e.delete(0,tk.END)
        cb_status.set('Aktif'); lbl_pesan.config(text="")

    def simpan():
        id_v=widgets['e_id'].get().strip(); nama_v=widgets['e_nama'].get().strip()
        if not id_v:   messagebox.showwarning("Peringatan","ID Customer tidak boleh kosong!"); return
        if not nama_v: messagebox.showwarning("Peringatan","Nama Customer tidak boleh kosong!"); return
        for c in data_customer:
            if c['id']==id_v:
                messagebox.showerror("Error",f"ID '{id_v}' sudah ada!"); return
        data_customer.append({
            'id':id_v,'nama':nama_v,
            'telp':widgets['e_telp'].get().strip(),
            'email':widgets['e_email'].get().strip(),
            'alamat':widgets['e_alamat'].get().strip(),
            'status':cb_status.get()
        })
        tampilkan(); reset()
        lbl_pesan.config(text=f"✅ Customer '{nama_v}' berhasil disimpan!", foreground="#16a34a")

    def update():
        id_v=widgets['e_id'].get().strip()
        if not id_v: messagebox.showwarning("Peringatan","Masukkan ID yang ingin diupdate!"); return
        for c in data_customer:
            if c['id']==id_v:
                c['nama']=widgets['e_nama'].get().strip()
                c['telp']=widgets['e_telp'].get().strip()
                c['email']=widgets['e_email'].get().strip()
                c['alamat']=widgets['e_alamat'].get().strip()
                c['status']=cb_status.get()
                tampilkan(); reset()
                lbl_pesan.config(text=f"✅ Customer ID '{id_v}' berhasil diupdate!", foreground="#2563eb"); return
        messagebox.showerror("Error",f"ID '{id_v}' tidak ditemukan!")

    def delete():
        global data_customer
        id_v=widgets['e_id'].get().strip()
        if not id_v: messagebox.showwarning("Peringatan","Masukkan ID yang ingin dihapus!"); return
        if not messagebox.askyesno("Konfirmasi",f"Yakin ingin menghapus ID '{id_v}'?"): return
        sblm=len(data_customer)
        data_customer=[c for c in data_customer if c['id']!=id_v]
        if len(data_customer)<sblm:
            tampilkan(); reset()
            lbl_pesan.config(text=f"🗑️ Customer ID '{id_v}' berhasil dihapus!", foreground="#dc2626")
        else:
            messagebox.showerror("Error",f"ID '{id_v}' tidak ditemukan!")

    def isi_form(event):
        sel=tree.focus()
        if not sel: return
        vals=tree.item(sel,'values')
        if not vals: return
        reset()
        keys=['e_id','e_nama','e_telp','e_email','e_alamat']
        for k,v in zip(keys,vals): widgets[k].insert(0,v)
        cb_status.set(vals[5])
        lbl_pesan.config(text=f"📝 Data ID '{vals[0]}' dimuat ke form.", foreground="#7c3aed")

    tree.bind('<ButtonRelease-1>', isi_form)

    frame_tombol = tk.Frame(frame_kiri, bg='#0f172a')
    frame_tombol.grid(row=13, column=0, sticky='ew', pady=(16,4))
    buat_tombol(frame_tombol,"💾 Simpan", simpan,  "#1d4ed8","#1e40af").pack(side='left',padx=(0,6))
    buat_tombol(frame_tombol,"✏️ Update", update,  "#d97706","#b45309").pack(side='left',padx=(0,6))
    buat_tombol(frame_tombol,"🗑️ Delete", delete,  "#b91c1c","#991b1b").pack(side='left',padx=(0,6))
    buat_tombol(frame_tombol,"🔄 Reset",  reset,   "#374151","#4b5563").pack(side='left')

    parent.grid_columnconfigure(0, weight=1)
    parent.grid_columnconfigure(1, weight=2)
    parent.grid_rowconfigure(0, weight=1)


# ═══════════════════════════════════════════
# 5. ── TAB SUPPLIER ────────────────────────
# ═══════════════════════════════════════════
def build_tab_supplier(parent):
    lbl_style = {'background':'#0f172a','foreground':'#94a3b8','font':('Segoe UI',10),'anchor':'w'}
    ent_style = {'bg':'#1e293b','fg':'#f1f5f9','font':('Segoe UI',10),'relief':'flat','bd':0,'insertbackground':'white'}

    frame_kiri = ttk.LabelFrame(parent, text="  🏭 Form Input Supplier  ", padding=(16,12))
    frame_kiri.grid(row=0, column=0, padx=(14,7), pady=14, sticky='nsew')

    fields_sup = [
        ("ID Supplier:",    'e_id'),
        ("Nama Supplier:",  'e_nama'),
        ("No. Telepon:",    'e_telp'),
        ("Email:",          'e_email'),
        ("Alamat:",         'e_alamat'),
        ("Nama Kontak PIC:","e_pic"),
    ]
    widgets = {}
    for i,(lbl,key) in enumerate(fields_sup):
        tk.Label(frame_kiri, text=lbl, **lbl_style).grid(row=i*2, column=0, sticky='w', pady=(8,2))
        e = tk.Entry(frame_kiri, width=33, **ent_style)
        e.grid(row=i*2+1, column=0, sticky='ew', pady=(0,2), ipady=5)
        widgets[key] = e

    tk.Label(frame_kiri, text="Kategori Suplai:", **lbl_style).grid(row=12, column=0, sticky='w', pady=(8,2))
    cb_kategori = ttk.Combobox(frame_kiri,
                               values=['Makanan','Minuman','Elektronik','Kebersihan','Umum','Lainnya'],
                               state='readonly', width=30, font=('Segoe UI',10))
    cb_kategori.set('Umum')
    cb_kategori.grid(row=13, column=0, sticky='ew', pady=(0,2))

    tk.Label(frame_kiri, text="Status:", **lbl_style).grid(row=14, column=0, sticky='w', pady=(8,2))
    cb_status = ttk.Combobox(frame_kiri, values=['Aktif','Tidak Aktif','Blacklist'],
                             state='readonly', width=30, font=('Segoe UI',10))
    cb_status.set('Aktif')
    cb_status.grid(row=15, column=0, sticky='ew', pady=(0,2))

    lbl_pesan = tk.Label(frame_kiri, text="", bg='#0f172a', font=('Segoe UI',10,'bold'), anchor='w')
    lbl_pesan.grid(row=18, column=0, sticky='w', pady=(8,0))

    # Tabel
    frame_kanan = ttk.LabelFrame(parent, text="  📊 Data Supplier  ", padding=(12,10))
    frame_kanan.grid(row=0, column=1, padx=(7,14), pady=14, sticky='nsew')

    lbl_info = tk.Label(frame_kanan, text="🏭 0 supplier terdaftar",
                        bg='#1e3a5f', fg='#93c5fd', font=('Segoe UI',9), anchor='w', padx=10, pady=6)
    lbl_info.pack(fill='x', pady=(0,8))

    cols = ('ID','Nama','Telepon','Email','Alamat','PIC','Kategori','Status')
    tree = ttk.Treeview(frame_kanan, columns=cols, show='headings', height=16)
    for col,w in zip(cols,[70,130,100,150,130,110,90,75]):
        tree.heading(col, text=col); tree.column(col, width=w, anchor='center')
    tree.tag_configure('genap',  background='#0f172a')
    tree.tag_configure('ganjil', background='#1e293b')
    sb = ttk.Scrollbar(frame_kanan, orient='vertical', command=tree.yview)
    tree.configure(yscrollcommand=sb.set)
    tree.pack(side='left', fill='both', expand=True)
    sb.pack(side='right', fill='y')
    tk.Label(frame_kanan, text="💡 Klik baris tabel untuk mengisi form otomatis",
             bg='#0f172a', fg='#475569', font=('Segoe UI',9,'italic')).pack(pady=(6,0))

    def tampilkan():
        for r in tree.get_children(): tree.delete(r)
        aktif = sum(1 for s in data_supplier if s['status']=='Aktif')
        for i,item in enumerate(data_supplier):
            tag='genap' if i%2==0 else 'ganjil'
            tree.insert('',tk.END,values=(
                item['id'],item['nama'],item['telp'],item['email'],
                item['alamat'],item['pic'],item['kategori'],item['status']
            ),tags=(tag,))
        lbl_info.config(text=f"🏭 {len(data_supplier)} supplier terdaftar   |   ✅ Aktif: {aktif}")

    def reset():
        for e in widgets.values(): e.delete(0,tk.END)
        cb_kategori.set('Umum'); cb_status.set('Aktif'); lbl_pesan.config(text="")

    def simpan():
        id_v=widgets['e_id'].get().strip(); nama_v=widgets['e_nama'].get().strip()
        if not id_v:   messagebox.showwarning("Peringatan","ID Supplier tidak boleh kosong!"); return
        if not nama_v: messagebox.showwarning("Peringatan","Nama Supplier tidak boleh kosong!"); return
        for s in data_supplier:
            if s['id']==id_v:
                messagebox.showerror("Error",f"ID '{id_v}' sudah ada!"); return
        data_supplier.append({
            'id':id_v,'nama':nama_v,
            'telp':widgets['e_telp'].get().strip(),
            'email':widgets['e_email'].get().strip(),
            'alamat':widgets['e_alamat'].get().strip(),
            'pic':widgets['e_pic'].get().strip(),
            'kategori':cb_kategori.get(),
            'status':cb_status.get()
        })
        tampilkan(); reset()
        lbl_pesan.config(text=f"✅ Supplier '{nama_v}' berhasil disimpan!", foreground="#16a34a")

    def update():
        id_v=widgets['e_id'].get().strip()
        if not id_v: messagebox.showwarning("Peringatan","Masukkan ID yang ingin diupdate!"); return
        for s in data_supplier:
            if s['id']==id_v:
                s['nama']=widgets['e_nama'].get().strip()
                s['telp']=widgets['e_telp'].get().strip()
                s['email']=widgets['e_email'].get().strip()
                s['alamat']=widgets['e_alamat'].get().strip()
                s['pic']=widgets['e_pic'].get().strip()
                s['kategori']=cb_kategori.get()
                s['status']=cb_status.get()
                tampilkan(); reset()
                lbl_pesan.config(text=f"✅ Supplier ID '{id_v}' berhasil diupdate!", foreground="#2563eb"); return
        messagebox.showerror("Error",f"ID '{id_v}' tidak ditemukan!")

    def delete():
        global data_supplier
        id_v=widgets['e_id'].get().strip()
        if not id_v: messagebox.showwarning("Peringatan","Masukkan ID yang ingin dihapus!"); return
        if not messagebox.askyesno("Konfirmasi",f"Yakin ingin menghapus ID '{id_v}'?"): return
        sblm=len(data_supplier)
        data_supplier=[s for s in data_supplier if s['id']!=id_v]
        if len(data_supplier)<sblm:
            tampilkan(); reset()
            lbl_pesan.config(text=f"🗑️ Supplier ID '{id_v}' berhasil dihapus!", foreground="#dc2626")
        else:
            messagebox.showerror("Error",f"ID '{id_v}' tidak ditemukan!")

    def isi_form(event):
        sel=tree.focus()
        if not sel: return
        vals=tree.item(sel,'values')
        if not vals: return
        reset()
        keys=['e_id','e_nama','e_telp','e_email','e_alamat','e_pic']
        for k,v in zip(keys,vals): widgets[k].insert(0,v)
        cb_kategori.set(vals[6]); cb_status.set(vals[7])
        lbl_pesan.config(text=f"📝 Data ID '{vals[0]}' dimuat ke form.", foreground="#7c3aed")

    tree.bind('<ButtonRelease-1>', isi_form)

    frame_tombol = tk.Frame(frame_kiri, bg='#0f172a')
    frame_tombol.grid(row=17, column=0, sticky='ew', pady=(16,4))
    buat_tombol(frame_tombol,"💾 Simpan", simpan,  "#1d4ed8","#1e40af").pack(side='left',padx=(0,6))
    buat_tombol(frame_tombol,"✏️ Update", update,  "#d97706","#b45309").pack(side='left',padx=(0,6))
    buat_tombol(frame_tombol,"🗑️ Delete", delete,  "#b91c1c","#991b1b").pack(side='left',padx=(0,6))
    buat_tombol(frame_tombol,"🔄 Reset",  reset,   "#374151","#4b5563").pack(side='left')

    parent.grid_columnconfigure(0, weight=1)
    parent.grid_columnconfigure(1, weight=2)
    parent.grid_rowconfigure(0, weight=1)


# ═══════════════════════════════════════════
# 6. WINDOW UTAMA + NOTEBOOK
# ═══════════════════════════════════════════
root = tk.Tk()
root.title("📦 Sistem Manajemen Barang, Customer & Supplier")
root.geometry("980x680")
root.configure(bg="#0f172a")
root.resizable(True, True)

# ── Style ttk ──────────────────────────────
style = ttk.Style()
style.theme_use('clam')

style.configure('TLabel',      background='#0f172a', foreground='#cbd5e1', font=('Segoe UI',10))
style.configure('TEntry',      fieldbackground='#1e293b', foreground='#f1f5f9', font=('Segoe UI',10))
style.configure('TCombobox',   fieldbackground='#1e293b', foreground='#f1f5f9', font=('Segoe UI',10))
style.configure('TFrame',      background='#0f172a')
style.configure('TLabelframe', background='#0f172a', foreground='#38bdf8')
style.configure('TLabelframe.Label', background='#0f172a', foreground='#38bdf8',
                font=('Segoe UI',10,'bold'))

style.configure('Treeview',
    background='#0f172a', foreground='#cbd5e1',
    rowheight=28, fieldbackground='#0f172a', font=('Segoe UI',10))
style.configure('Treeview.Heading',
    background='#1e3a5f', foreground='#38bdf8',
    font=('Segoe UI',10,'bold'), relief='flat')
style.map('Treeview', background=[('selected','#1e40af')])

# Notebook style
style.configure('TNotebook',            background='#0f172a', borderwidth=0)
style.configure('TNotebook.Tab',
    background='#1e293b', foreground='#94a3b8',
    font=('Segoe UI',10,'bold'), padding=[14,8])
style.map('TNotebook.Tab',
    background=[('selected','#1e3a5f'),('active','#1e3a5f')],
    foreground=[('selected','#38bdf8'),('active','#38bdf8')])

# ── Notebook ───────────────────────────────
nb = ttk.Notebook(root)
nb.pack(fill='both', expand=True, padx=6, pady=6)

tab_barang   = ttk.Frame(nb, style='TFrame')
tab_customer = ttk.Frame(nb, style='TFrame')
tab_supplier = ttk.Frame(nb, style='TFrame')

nb.add(tab_barang,   text='  📦 Barang  ')
nb.add(tab_customer, text='  👤 Customer  ')
nb.add(tab_supplier, text='  🏭 Supplier  ')

build_tab_barang(tab_barang)
build_tab_customer(tab_customer)
build_tab_supplier(tab_supplier)

root.mainloop()
