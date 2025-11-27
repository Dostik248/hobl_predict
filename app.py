from flask import Flask, render_template, request

app = Flask(__name__)

def copd_risk(yosh, kuniga_sigaret, yillar_chekan,
               vazn, boi, yomon_havo,
               balgam_yo_tal, ertalab_balgam,
               nafas_qisishi, allergiya):
    """
    Yangilangan HOBL risk funktsiyasi.
    - yosh: int
    - kuniga_sigaret: int (dona)
    - yillar_chekan: int (necha yil chekkan)
    - vazn: kg
    - boi: cm
    - qolganlar: bool
    Returns: total (int), risk (str)
    """

    # --- 1) Yosh (to'liq qamrov)
    if yosh <= 40:
        ball_yosh = 0
    elif 41 <= yosh <= 49:
        ball_yosh = 2
    elif 50 <= yosh <= 59:
        ball_yosh = 4
    elif 60 <= yosh <= 69:
        ball_yosh = 8
    else:
        ball_yosh = 10

    # --- 2) Pack-years hisoblash (to'g'ri formula)
    try:
        pack_years = (kuniga_sigaret / 20.0) * max(0, int(yillar_chekan))
    except Exception:
        pack_years = 0

    if pack_years < 15:
        chekish_score = 0
    elif 15 <= pack_years < 25:
        chekish_score = 2
    elif 25 <= pack_years < 50:
        chekish_score = 3
    else:  # pack_years >= 50
        chekish_score = 7

    # --- 3) BMI, boi==0 ga tekshiruv
    if boi <= 0:
        # boi noto'g'ri kiritilgan, BMI hisoblanmaydi — minimal ball
        ball_bmi = 0
    else:
        bmi = vazn / ((boi / 100.0) ** 2)
        if bmi < 18.5:
            # juda oz — xavf bor
            ball_bmi = 5
        elif 18.5 <= bmi < 25.4:
            ball_bmi = 0
        elif 25.4 <= bmi < 29.7:
            ball_bmi = 1
        else:
            ball_bmi = 0

    # --- 4) Havo ta'siri
    ball_havo = 3 if yomon_havo else 0

    # --- 5) Shamollashsiz balg'amli yo'tal
    ball_balgam = 3 if balgam_yo_tal else 0

    # --- 6) Ertalab balg'am
    ball_ertalab = 3 if ertalab_balgam else 0

    # --- 7) Nafas qisishi (agar ha bo'lsa qo'shamiz)
    ball_nafas = 4 if nafas_qisishi else 0

    # --- 8) Allergiya (allergiya bo'lsa, HOBLga emas balki astmaga ishora bo'lishi mumkin,
    # lekin biz uni neytral yoki kamaytiruvchi tarzda belgilaymiz)
    ball_allergiya = -2 if allergiya else 0
    # (manfiy ball qo'yish ixtiyoriy; agar istasangiz 0/3 ga o'zgartiring)

    # Umumiy
    total = (ball_yosh + chekish_score + ball_bmi + ball_havo +
             ball_balgam + ball_ertalab + ball_nafas + ball_allergiya)

    # Risk
    if total >= 17:
        risk = "Diagnos: HOBL ehtimoli yuqori"
    else:
        risk = "Boshqa kasallik (masalan: bronxial astma)ni tekshiring"

    return int(total), risk


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        form = request.form
        try:
            yillar_chekan = int(form.get("yillar_chekan", 0))
            total, risk = copd_risk(
                yosh=int(form.get("yosh", 0)),
                kuniga_sigaret=int(form.get("kuniga_sigaret", 0)),
                yillar_chekan=int(request.form.get("yillar_chekan", 0)),
                vazn=float(form.get("vazn", 0)),
                boi=float(form.get("boi", 0)),
                yomon_havo="yomon_havo" in form,
                balgam_yo_tal="balgam_yo_tal" in form,
                ertalab_balgam="ertalab_balgam" in form,
                nafas_qisishi="nafas_qisishi" in form,
                allergiya="allergiya" in form
            )
            result = f"Ball: {total} | {risk}"
        except ValueError:
            result = "Iltimos, raqamli maydonlarga to'g'ri qiymat kiriting."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)