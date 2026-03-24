from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ─── Data Portofolio ───────────────────────────────────────────
PORTFOLIO_DATA = {
    "name": "Samuel Stevenson Situmorang",
    "title": "AgriManager, Farmer",
    "tagline": "Tempat Portofolio Saya",
    "about": "Saya merupakan seorang agritech enthuasiast yang menyukai hidroponik, irigasi tetes, dan otomasi greenhouse.",
    "email": "samuelsteveson11@gmail.com",
    "linkedin": "https://linkedin.com/in/",
    "skills": [
        {"name": "Python / Flask", "level": 92},
        {"name": "React / Next.js", "level": 88},
        {"name": "UI/UX Design", "level": 85},
        {"name": "PostgreSQL", "level": 80},
        {"name": "Docker & DevOps", "level": 75},
        {"name": "TypeScript", "level": 83},
    ],
    "projects": [
        {
            "title": "NexaShop",
            "desc": "Platform e-commerce full-stack dengan sistem pembayaran real-time dan dashboard analitik canggih.",
            "tags": ["React", "Flask", "PostgreSQL", "Stripe"],
            "color": "#6C63FF",
            "icon": "🛒",
            "link": "#",
        },
        {
            "title": "AuraAI",
            "desc": "Aplikasi AI generatif untuk pembuatan konten otomatis dengan antarmuka yang intuitif.",
            "tags": ["Python", "OpenAI API", "Next.js", "Redis"],
            "color": "#FF6584",
            "icon": "🤖",
            "link": "#",
        },
        {
            "title": "MeteoMap",
            "desc": "Dashboard cuaca interaktif dengan visualisasi data real-time dan prediksi berbasis ML.",
            "tags": ["D3.js", "FastAPI", "WebSocket", "TensorFlow"],
            "color": "#43E97B",
            "icon": "🌦️",
            "link": "#",
        },
        {
            "title": "VaultPass",
            "desc": "Password manager end-to-end encrypted dengan sinkronisasi multi-device yang aman.",
            "tags": ["Rust", "AES-256", "React Native", "SQLite"],
            "color": "#F7971E",
            "icon": "🔐",
            "link": "#",
        },
    ],
    "experiences": [
        {
            "role": "Senior Full-Stack Developer",
            "company": "TechNova Inc.",
            "period": "2023 — Sekarang",
            "desc": "Memimpin tim pengembangan produk SaaS untuk 50k+ pengguna aktif.",
        },
        {
            "role": "Frontend Engineer",
            "company": "Pixel Studio",
            "period": "2021 — 2023",
            "desc": "Membangun komponen UI library yang digunakan di 12 produk internal.",
        },
        {
            "role": "Backend Developer",
            "company": "DataFlow Co.",
            "period": "2019 — 2021",
            "desc": "Merancang arsitektur microservices yang menangani 1M+ request/hari.",
        },
    ],
}


@app.route("/")
def index():
    return render_template("index.html", data=PORTFOLIO_DATA)


@app.route("/api/contact", methods=["POST"])
def contact():
    """Endpoint untuk form kontak"""
    payload = request.get_json()
    name = payload.get("name", "").strip()
    email = payload.get("email", "").strip()
    message = payload.get("message", "").strip()

    if not all([name, email, message]):
        return jsonify({"success": False, "msg": "Semua field harus diisi!"}), 400

    # TODO: Tambahkan integrasi email (smtplib / SendGrid)
    print(f"[CONTACT] From: {name} <{email}>\nMessage: {message}\n")

    return jsonify({"success": True, "msg": "Pesan berhasil dikirim! Terima kasih 🎉"})


if __name__ == "__main__":
    app.run(debug=True)
