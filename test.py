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

        elif file_type == "pdf":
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