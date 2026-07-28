# 🔗 URLS – Modern URL Shortener

A sleek and minimal **URL Shortener** built with **Django**, featuring a modern dark-themed UI inspired by contemporary portfolio websites. It allows users to shorten long URLs into unique 6-character links, redirect them to the original destination, and maintain a complete history of generated URLs.

---

## ✨ Features

- 🔗 Generate unique 6-character short URLs
- 🌐 Redirect short URLs to the original website
- ✅ URL validation before shortening
- ♻️ Prevent duplicate URL mappings
- 📜 View history of all generated URLs
- 🎨 Clean, modern, responsive UI
- ⚡ Fast and lightweight

---

## 📸 Screenshots

### 🏠 Home Page

<p align="center">
    <img src="assets/home.png" alt="Home Page" width="900">
</p>

---

### 🔗 Generated Short URL

<p align="center">
    <img src="assets/result.png" alt="Generated URL" width="900">
</p>

---

### 📜 URL History

<p align="center">
    <img src="assets/history.png" alt="History Page" width="900">
</p>

---

## 🛠️ Tech Stack

### Backend
- Django 5
- SQLite3

### Frontend
- HTML5
- CSS3
- Remix Icons

---

## 📂 Project Structure

```
URLS/
│
├── assets/
│   ├── home.png
│   ├── result.png
│   └── history.png
│
├── static/
├── templates/
├── urlshort/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── manage.py
├── db.sqlite3
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/your-username/URLS.git
```

### Navigate into the project

```bash
cd URLS
```

### Create a virtual environment

```bash
python -m venv env
```

### Activate the virtual environment

**Windows**

```bash
env\Scripts\activate
```

**Linux/macOS**

```bash
source env/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run database migrations

```bash
python manage.py migrate
```

### Start the development server

```bash
python manage.py runserver
```

Open your browser and visit

```
http://127.0.0.1:8000/
```

---

## ⚙️ How It Works

1. Enter a valid URL.
2. The application validates the URL.
3. If the URL already exists in the database, the existing short link is returned.
4. Otherwise:
   - A unique 6-character code is generated.
   - The mapping is stored in the database.
5. Visiting the shortened URL redirects users to the original website.
6. Every generated URL is stored and can be viewed from the **History** page.

---

## 🎯 Future Improvements

- 👤 User Authentication
- 📊 Click Analytics
- 📱 QR Code Generation
- ✏️ Custom Short URLs
- ⏳ Link Expiration
- 📋 One-click Copy Button
- 🌍 Custom Domain Support
- 📡 REST API

---

## 👨‍💻 Author

**Abhinav Sahoo**

- GitHub: https://github.com/Abhinav-Sahoo-04/
- LinkedIn: https://linkedin.com/in/abhinav-sahoo-669816276/

---

## ⭐ Show Your Support

If you found this project helpful or interesting, please consider giving it a **⭐ Star** on GitHub.

It helps the project reach more developers and motivates further improvements.

---

## 📄 License

This project is licensed under the **MIT License**.

Feel free to use, modify, and distribute it.
