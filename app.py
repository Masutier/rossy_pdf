import io
import os
import json
import hashlib
import pandas as pd
import sqlite3 as sql3
from pathlib import Path
from datetime import datetime, date, timedelta
from flask import Flask, flash, render_template, request, redirect, url_for, send_file
from werkzeug.utils import secure_filename
from pypdf import PdfReader, PdfWriter
from PyPDF2 import PdfWriter, PdfReader
from pdf2image import convert_from_bytes, convert_from_path
from utils import crearFolder
from dbs.dbs import *

with open("dbs/rossy.json") as config_file:
    config = json.load(config_file)

app = Flask(__name__)
app.config['SECRET_KEY'] = config['SECRET_KEY']
x = datetime.now()
month = x.strftime("%b")

origen_path = Path.home() / "Downloads"
DESTINY_PATH = Path.home() / "Documents" / "catalogRossy" / "destiny"
DESTINY_PATH.mkdir(parents=True, exist_ok=True)


@app.route("/")
def home():
    catalogList = []
    chkFolder = os.path.isdir(DESTINY_PATH)

    if not chkFolder:
        flash('No se encontraron catalogos anteriores.')
        return render_template('pdfLoad.html', title="PDF App",)
    else:
        catalogList = os.listdir(DESTINY_PATH)
        catalogList.sort()
        return render_template('pdfTool.html', title="List of pdf", catalogList=catalogList)


@app.route("/pdfload")
def pdfload():

    return render_template('pdfLoad.html', title="PDF Load",)


@app.route("/prosses_pdf", methods=["POST"])
def prosses_pdf():
    inFilePdf = request.files['catalogFile']
    filename = secure_filename(inFilePdf.filename)
    filepath = os.path.join(DESTINY_PATH, filename)
    filenamex = filename.split('.')

    inFilePdf.save(filepath)
    endDir = crearFolder(DESTINY_PATH, filenamex, month)

    file_type = request.form.get("fileType")  # "jpg" or "pdf"

    try:
        if file_type == "jpg":
            # Your existing JPG logic
            pages = convert_from_path(filepath, 95)
            for count, page in enumerate(pages):
                page.save(endDir + "/" + filenamex[0] + "_" + str(count) + ".jpg")

        else:
            # Split PDF: one page per file
            reader = PdfReader(filepath)
            for count, page in enumerate(reader.pages):
                writer = PdfWriter()
                writer.add_page(page)
                out_name = endDir + "/" + filenamex[0] + "_" + str(count) + ".pdf"
                with open(out_name, "wb") as f:
                    writer.write(f)

        return redirect(url_for('home'))

    except Exception as e:
        flash(f'Error processing files: {str(e)}')
        return redirect('/')

    flash('El archivo se leyo correctamente.')
    return render_template("splitPdf.html", title="Extract", inFilePdf=inFilePdf)
    

if __name__ == "__main__":
    app.run(debug=True)
