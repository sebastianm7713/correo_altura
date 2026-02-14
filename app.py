from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from send_email import send_email
from sqlalchemy import func

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:1234@localhost/height_collector'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Data(db.Model):
    __tablename__ = 'data'
    id = db.Column(db.Integer, primary_key=True)
    email_ = db.Column(db.String(120), unique=True)
    height_ = db.Column(db.Integer)

    def __init__(self, email_, height_):
        self.email_ = email_
        self.height_ = height_

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/success", methods=["POST"])
def success():
    email = request.form["email_name"]
    height = int(request.form["height_name"])  # 👈 importante

    # verificar si el email ya existe
    exists = db.session.query(Data).filter(Data.email_ == email).first()

    if exists:
        print(f"[DUPLICADO] Email ya registrado: {email}")
        return render_template(
            "index.html",
            text="Seems like we've got something from that email address already!"
        )

    # guardar datos
    data = Data(email, height)
    db.session.add(data)
    db.session.commit()

    # calcular estadísticas
    average_height = db.session.query(func.avg(Data.height_)).scalar()
    average_height = round(average_height, 1)
    count = db.session.query(Data.id).count()

    # enviar email (AHORA SÍ)
    send_email(email, height, average_height, count)

    # imprimir en consola
    print("✔️ NUEVO REGISTRO")
    print(f"Email: {email}")
    print(f"Height: {height} cm")
    print(f"Promedio: {average_height} cm")
    print(f"Total registros: {count}")
    print("-" * 30)

    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
