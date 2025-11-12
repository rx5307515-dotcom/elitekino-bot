# 🎬 Elite Kino Topar Bot

O'zbek kinolarini ulashish, baholash va boshqarish uchun premium Telegram bot platformasi. Dark Netflix uslubida!

## ✨ Imkoniyatlar

### 👤 Foydalanuvchilar uchun:
- 🆕 Yangi qo'shilgan kinolarni ko'rish
- 🏆 Top reyting kinolar
- 🎭 Janr bo'yicha qidirish
- 🌍 Mamlakat bo'yicha qidirish
- 🔢 Kod orqali kino topish
- ⭐ Kinolarni baholash (1-10)
- 💬 Fikr yozish va fikrlarni ko'rish
- 💾 Sevimli kinolarni saqlash
- 🎥 O'xshash kinolar tavsiyasi
- 🎲 Tasodifiy kino tanlash

### 👨‍💼 Admin uchun:
- 📤 .mp4 video yuklash orqali avtomatik kino qo'shish
- 🤖 Dialog asosida kino ma'lumotlarini to'ldirish
- 📊 Reyting va baholash tizimi

## 🚀 O'rnatish

### 1. Kerakli ma'lumotlar

Telegram bot yaratish:
1. Telegram'da @BotFather ga `/newbot` buyrug'ini yuboring
2. Bot nomini va username'ini kiriting
3. Olingan **BOT_TOKEN** ni saqlang

Telegram ID bilish:
1. @userinfobot ga `/start` yuboring
2. Sizning **ID** raqamingizni ko'ring

### 2. Secrets sozlash

Replit Secrets'ga quyidagilarni qo'shing:
- `BOT_TOKEN` - Telegram bot tokeningiz
- `ADMIN_ID` - Sizning Telegram ID raqamingiz
- `DATABASE_URL` - PostgreSQL URL (avtomatik berilgan)

### 3. Bot'ni ishga tushirish

```bash
python main.py
```

## 📁 Loyiha strukturasi

```
.
├── main.py                 # Bot'ning asosiy fayli
├── database/
│   ├── db.py              # Database ulanish
│   ├── models.py          # Movie va User modellari
│   └── review_manager.py  # Fikrlar boshqaruvi
├── handlers/
│   ├── start_menu.py      # /start buyrug'i
│   ├── user_handlers.py   # Foydalanuvchi handler'lari
│   ├── callback_logic.py  # Inline tugmalar logikasi
│   └── admin_autoadd.py   # Admin auto-upload
└── utils/
    ├── config.py          # Konfiguratsiya
    ├── keyboards.py       # Inline klaviaturalar
    └── formatters.py      # Matn formatlash
```

## 🎨 Dark Netflix uslubi

Bot interfeysi zamonaviy Netflix platformasi uslubida yaratilgan:
- 🌑 Qora fon
- ✨ Minimal emoji'lar
- 🎬 Professional kino kartalar
- 📊 Interaktiv baholash tizimi

## 🔧 Database strukturasi

### Movies jadvali
- id, name, year, country, genre, actors
- description, rating, rating_count, code
- video_file_id, created_at

### Reviews jadvali
- id, movie_code, user_id, username
- text, rating, date

### Users jadvali
- id, user_id, username
- saved_movies[], created_at

## 📝 Foydalanish

### Foydalanuvchi:
1. Bot'ga `/start` yuboring
2. Menyudan kerakli bo'limni tanlang
3. Kinoni ko'ring, baholang, fikr bildiring

### Admin (kino qo'shish):
1. Bot'ga .mp4 video yuboring
2. Bot savollarga javob bering:
   - Kino nomi?
   - Yili?
   - Janri?
   - Davlati?
   - Aktyorlar?
   - Tavsif?
   - Reyting?
   - Kod?
3. ✅ Kino avtomatik qo'shiladi!

## 🛠 Texnologiyalar

- Python 3.11+
- aiogram 3.x (Telegram Bot API)
- PostgreSQL (Database)
- psycopg2-binary
- python-dotenv

## 📞 Yordam

Muammolar yoki savollar bo'lsa, bot yaratuvchisiga murojaat qiling.

---

💎 **Elite Kino Topar Bot** - Premium kino platformasi
