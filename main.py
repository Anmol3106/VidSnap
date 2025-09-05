import os
from flask import Flask, render_template,request
import uuid
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = "user_uploads"
allowed_extensions = {"jpg", "png","jpeg"}

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
# app.config["ALLOWED_EXTENSIONS"] = allowed_extensions

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods=["GET", "POST"])
def create():
    my_id=uuid.uuid4()
    if request.method == "POST":
        print(request.files.keys())
        rec_id = request.form.get("uuid")
        desc = request.form.get("text")
        for key,value in request.files.items():
            print(f"File {key}: {value}")
            #upload the file
            file=request.files[key]
            if file:
                filename = secure_filename(file.filename)
                os.makedirs(os.path.join(app.config["UPLOAD_FOLDER"], rec_id), exist_ok=True)
                file.save(os.path.join(app.config["UPLOAD_FOLDER"], rec_id, filename))
                print(f"Uploaded {filename} successfully.")
            with open(os.path.join(app.config["UPLOAD_FOLDER"], rec_id, "desc.txt"), "w") as f:
                f.write(desc)

    return render_template("create.html", my_id=my_id)

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

app.run(debug=True)