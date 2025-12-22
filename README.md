HOBL (Surunkali obstruktiv o'pka kasalligi) Diagnostika Veb-ilovasi
Loyiha haqida
Bu Flask framework'ida yaratilgan veb-ilova bo'lib, 8 ta asosiy belgi asosida HOBL (Surunkali obstruktiv o'pka kasalligi) xavfini baholash uchun mo'ljallangan. Dastur foydalanuvchidan asosiy demografik ma'lumotlar va sog'lik holati haqida ma'lumotlarni so'rab, hisoblash algoritmi orqali xavf darajasini aniqlaydi.

O'rnatish qadamlari
Talablar
Python 3.7+

Flask

Bootstrap 5

O'rnatish
Repozitoriyani klonlang yoki fayllarni yuklab oling

bash
git clone [repository-url]
cd copd-diagnostic-tool
Virtual muhit yarating va faollashtiring

bash
python -m venv venv
# Windows uchun:
venv\Scripts\activate
# Mac/Linux uchun:
source venv/bin/activate
Kerakli paketlarni o'rnating

bash
pip install flask
Ilovani ishga tushiring

bash
python app.py
Brauzerda quyidagi manzilga kiring

text
http://localhost:5000
Fayl tuzilishi
text
hobl-diagnostika/
│
├── app.py              # Asosiy Flask ilovasi
├── templates/
│   └── index.html      # Asosiy HTML sahifa
└── static/
    └── style.css       # CSS fayl (agar mavjud bo'lsa)
Foydalanish
Asosiy funksiyalar
Foydalanuvchi ma'lumotlarini kiritish

Yosh (40-70+)

Kunda chekiladigan sigaret soni

Chekish muddati (yil)

Vazn (kg)

Bo'y (sm)

Yomon havoga ta'sir qilish

Shamollashsiz balg'amli yo'tal

Ertalab balg'am

Nafas qisishi

Allergiya

Xavf baholash algoritmi

Yoshga qarab ball (0-10)

Pack-years hisobi (0-7)

BMI hisobi (-)

Qo'shimcha belgilar (har biri 0-4 ball)

Natija ko'rsatish

Jami ball (0-30+)

Xavf darajasi:

≥17 ball: "HOBL ehtimoli yuqori"

<17 ball: "Boshqa kasallikni tekshiring"

Algoritm tafsilotlari
python
def copd_risk(yosh, kuniga_sigaret, yillar_chekan, vazn, boi, ...):
    """
    Hisoblash qadamlari:
    1. Yosh balli (yoshga qarab)
    2. Pack-years hisobi: (kuniga_sigaret/20) * yillar_chekan
    3. BMI hisobi: vazn / (boi/100)^2
    4. Qo'shimcha belgilar ballari
    """
Texnik jihatlar
Asosiy kutubxonalar
Flask: Veb-framework

Bootstrap 5: Frontend dizayn

HTML5/CSS3: Sahifa tuzilishi va uslublar

Xavfsizlik choralari
Forma validatsiyasi

Input sanitizatsiyasi

Xato boshqaruvi

HOBL haqida ma'lumot
HOBL (Surunkali obstruktiv o'pka kasalligi) - bu surunkali ravishda rivojlanib boruvchi nafas olish kasalligi bo'lib, asosan tamaki chekish sabab bo'ladi. Asosiy belgilari:

Surunkali yo'tal va balg'am

Nafas qisishi

Tez-tez nafas yo'llari infektsiyalari

Muhim eslatmalar
Bu dastur faqat dastlabki skrining uchun mo'ljallangan

Aniq tashxis uchun mutaxassis shifokorga murojaat qilish zarur

Barcha ma'lumotlar maxfiylik asosida saqlanadi

Algoritm tibbiy adabiyotlar asosida ishlab chiqilgan

Rivojlantirish imkoniyatlari
Foydalanuvchi hisoblari

Natijalarni saqlash

Statistik tahlillar

Mobil ilova

Ko'p tilli qo'llab-quvvatlash

Muallif
© 2025 HOBL Diagnostika Veb-ilovasi

Dasturchi: [Sizning ismingiz]

Tibbiy maslahatchi: [Agar mavjud bo'lsa]

Litsenziya
Bu loyiha MIT litsenziyasi ostida tarqatiladi. Batafsil ma'lumot uchun LICENSE fayliga qarang.

Bog'lanish
Savol va takliflar uchun: [elektron pochta manzilingiz]

Ogohlantirish: Bu dastur tibbiy maslahat berish yoki kasallikni aniq tashxislash uchun mo'ljallanmagan. Har qanday sog'lik muammosi bo'yicha mutaxassis vrachga murojaat qiling.
