#!/usr/bin/python3
"""
app.py - Minimal Flask app with one HTML page having 3 sections: Home, CV, and Profile.
Python modules used:
"""

from flask import Flask, render_template, redirect, request, jsonify,flash,url_for
import traceback  
import requests
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config["SECRET_KEY"] = "e3354dd8cde6da36ed49d7934598a50f4b94a9a34b688c405522fbdb2da70eba"
app.config["SQLALCHEMY_DATABASE_URI"] = ("mysql+pymysql://ywouudgj_korotiuser:H}[cCnG#rFcAixG}@localhost/ywouudgj_korotiassociates")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)
class ContactMessage(db.Model):

    __tablename__ = "contact_messages"

    id = db.Column(db.Integer,primary_key=True)
    full_name = db.Column(db.String(150),nullable=False)
    email = db.Column(db.String(150),unique=True,nullable=False)
    phone = db.Column(db.String(30),nullable=False)
    message = db.Column(db.Text,nullable=False)
    time = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/leadership")
def leadership():
    return render_template("leadership.html")

@app.route("/contact", methods=["POST"])
def contact():
    try :
        full_name = request.form.get("full_name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        message = request.form.get("message")

        # Validate form
        if not full_name or not email or not phone or not message:
            flash("Please fill in all fields.","error")
            return redirect(url_for("index"))
        # Create contact message
        contact_message = ContactMessage(
                full_name=full_name,
                email=email,
                phone=phone,
                message=message
                )
        # Save to database
        db.session.add(contact_message)
        db.session.commit()
        flash("Your message has been sent successfully.","success")
        return redirect(url_for("index"))
    except Exception as e:
        traceback.print_exc()
        flash("An error comeback soon sorry for the incovince")
        return redirect(url_for("index"))



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)