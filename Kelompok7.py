
from flask import Flask, request, render_template, session, redirect, url_for
import os

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "summate-kunci-lokal-ubah-saat-hosting"
)


@app.route("/", methods=["GET", "POST"])
def hitung():

    hasil_tambah = None
    pesan_error = None
    angka1 = ""
    angka2 = ""

    if "history" not in session:
        session["history"] = []

    if request.method == "POST":

        action = request.form.get("action")

        # Menghapus semua riwayat
        if action == "reset_history":
            session["history"] = []
            return redirect(url_for("hitung"))

        # Menghitung penjumlahan
        if action == "calculate":

            angka1 = request.form.get("angka1", "")
            angka2 = request.form.get("angka2", "")

            try:
                a = int(angka1)
                b = int(angka2)

                hasil_tambah = a + b

                history = session["history"]

                history.insert(0, {
                    "a": a,
                    "b": b,
                    "hasil": hasil_tambah
                })

                session["history"] = history[:10]

            except ValueError:
                pesan_error = "Masukkan angka bulat yang valid."

    return render_template(
        "index.html",
        hasil_tambah=hasil_tambah,
        pesan_error=pesan_error,
        angka1=angka1,
        angka2=angka2,
        history=session["history"]
    )


if __name__ == "__main__":
    app.run(debug=True)

