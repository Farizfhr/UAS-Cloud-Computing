# Todo App untuk UAS Cloud Computing

Aplikasi web sederhana berbasis Flask dengan fitur CRUD, database, Docker Compose, health check, testing, dan CI/CD.

## Fitur
- Menampilkan daftar tugas
- Menambah tugas
- Menandai tugas selesai
- Menghapus tugas
- Health check endpoint

## Menjalankan lokal
1. pip install -r requirements.txt
2. copy .env.example .env
3. python app.py

## Menjalankan dengan Docker Compose
1. copy .env.example .env
2. docker compose up --build -d
3. buka http://localhost:5000

## Testing
- pytest -q
