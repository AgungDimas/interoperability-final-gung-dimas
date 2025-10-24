# 🎓 Campus Event Registration Platform

Proyek ini merupakan implementasi **Interoperability System** untuk manajemen event kampus.  
Sistem ini memperlihatkan integrasi antara **Backend (FastAPI)**, **Database (SQLite)**, dan **Frontend (HTML + Fetch API)**.

---

## 🧩 Fitur Utama

| Role | Fitur |
|------|--------|
| **User** | Melihat daftar event dan mendaftar sebagai peserta |
| **Admin** | Menambahkan, mengedit, dan menghapus event, serta melihat daftar peserta |
| **Bonus** | Token autentikasi admin (`secret123`), dokumentasi API otomatis (Swagger UI) |

---

## ⚙️ Teknologi yang Digunakan

- **FastAPI** – REST API Framework  
- **SQLite** – Database lokal  
- **SQLAlchemy** – ORM (Object Relational Mapping)  
- **HTML + Fetch API** – Frontend client  
- **Swagger UI** – Dokumentasi otomatis  

---

## 🚀 Cara Menjalankan Aplikasi

1. Clone / buka proyek
   ```bash
   cd nama_folder_proyek
2. Install dependencies
    pip install fastapi uvicorn sqlalchemy
3. Install backend server
     pip install -r requirement.txt
3. Jalankan aplikasi
    uvicorn main:app --reload
4. Akses di browser
    API Docs: http://127.0.0.1:8000/docs
    Frontend: http://127.0.0.1:8000/

---

Struktur Folder
📁 project/
| > __pycache__
│── static/
│    └── index.html
|    └── style.css
│── main.py
│── models.py
│── database.py
│── README.md
│── requirement.txt
└── campus.db

---

🔗 Daftar Endpoint API
Metode	   Endpoint	                    Deskripsi	Akses
GET	        /events	                Menampilkan semua event	Public (Admin/User)
POST	    /register	            Mendaftar ke event	Public
GET	        /participants	        Menampilkan daftar peserta	Admin
POST	    /admin/events	        Menambahkan event baru	Admin
PUT	        /admin/events/{id}	    Mengubah event	Admin
DELETE	    /admin/events/{id}	    Menghapus event	Admin
Token Admin: secret123

---

🚀 Screenshot Hasil Uji Coba
[tampilan ui swagger](screenshots/ui-swagger.png)
##Tampilan UI Admin dan User sama, tetapi admin menggunakan code rahasia jika ingin menambah, menghapus, mengedit event
[Get Root Code UI HTML](screenshots/get-root-ui.png)
[Detail Event](screenshots/detail-event.png)
[Create Event](screenshots/get-event.png)
[Create Event Sukses](screenshots/sukses-get-event.png)
[Mengubah data Event](screenshots/put-event.png)
[Berhasil mengubah data event](screenshots/sukses-put-item.png)
[Menghapus Event](screenshots/delete-event.png)
[Berhasil menghapus data event](screenshots/sukses-delete-event.png)

##Hasil Uji Coba User, user hanya dapat melakukan Register dan melihat Event 
[User melihat data event](screenshots/user-event.png)
[User register dan memilih daftar Event](screenshots/user-register.png)
[User berhasil register](screenshots/user-register-sukses.png)

##Hasil uji coba participants, menu ini hanya bisa diakses oleh admin dengan menggunakan code token
[Admin akan melihat data participant event](screenshots/admin-participant.png)
[Admin melihat data participant sukses](screenshots/admin-participant-sukses.png)