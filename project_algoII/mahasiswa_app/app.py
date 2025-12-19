from flask import Flask, render_template, request, redirect, session
from auth import auth_bp
from utils import load_data, save_data

app = Flask(__name__)
app.secret_key = "RAHASIA_123"
app.register_blueprint(auth_bp)

def login_required(f):
    def wrap(*a, **k):
        if "username" not in session: return redirect("/login")
        return f(*a, **k)
    wrap.__name__ = f.__name__
    return wrap

@app.route("/dashboard")
@login_required
def dashboard():
    mahasiswa = load_data(F_M)
    dosen = load_data(F_D)

    return render_template("dashboard.html",
                           total_mhs=len(mahasiswa),
                           total_dosen=len(dosen))

# ===== MAHASISWA =====
F_M = "data_mahasiswa.json"

@app.route("/mahasiswa")
@login_required
def mhs_index():
    data = load_data(F_M)
    return render_template("mahasiswa/index.html", mahasiswa=data)

@app.route("/mahasiswa/add", methods=["GET","POST"])
@login_required
def mhs_add():
    if request.method=="POST":
        data = load_data(F_M)
        data.append(dict(request.form))
        save_data(F_M, data)
        return redirect("/mahasiswa")
    return render_template("mahasiswa/form.html", action="Add")

@app.route("/mahasiswa/edit/<int:i>", methods=["GET","POST"])
@login_required
def mhs_edit(i):
    data = load_data(F_M)
    if request.method=="POST":
        data[i]=dict(request.form)
        save_data(F_M,data)
        return redirect("/mahasiswa")
    return render_template("mahasiswa/form.html", action="Edit", data=data[i])

@app.route("/mahasiswa/delete/<int:i>")
@login_required
def mhs_del(i):
    data=load_data(F_M); data.pop(i)
    save_data(F_M,data)
    return redirect("/mahasiswa")

# ===== DOSEN =====
F_D = "data_dosen.json"

@app.route("/dosen")
@login_required
def dosen_index():
    data = load_data(F_D)
    return render_template("dosen/index.html", dosen=data)

@app.route("/dosen/add", methods=["GET","POST"])
@login_required
def dosen_add():
    if request.method=="POST":
        data=load_data(F_D)
        data.append(dict(request.form))
        save_data(F_D,data)
        return redirect("/dosen")
    return render_template("dosen/form.html", action="Add")

@app.route("/dosen/edit/<int:i>", methods=["GET","POST"])
@login_required
def dosen_edit(i):
    data = load_data(F_D)
    if request.method=="POST":
        data[i]=dict(request.form)
        save_data(F_D,data)
        return redirect("/dosen")
    return render_template("dosen/form.html", action="Edit", data=data[i])

@app.route("/dosen/delete/<int:i>")
@login_required
def dosen_del(i):
    data=load_data(F_D); data.pop(i)
    save_data(F_D,data)
    return redirect("/dosen")

app.run(debug=True, host="0.0.0.0", port=8000)
