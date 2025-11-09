from flask import Flask, render_template, request, redirect, url_for, flash
import os
from werkzeug.utils import secure_filename
import uuid
from api.services.get_images import *

app = Flask(__name__)
app.secret_key = "supersecretkey"


# Register blueprint
app.register_blueprint(get_img_bp)


# Upload folder (absolute path)
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# Ensure folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


@app.route('/')
def upload_page():
    """Render upload page"""
    return render_template('upload.html') 


@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file uploads"""
    files = request.files.getlist('photos')
    uploaded_files = []

    for file in files:
        if file.filename != '':
            filename = secure_filename(file.filename)
            unique_filename = f"{uuid.uuid4().hex}_{filename}"
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_filename))
            uploaded_files.append(unique_filename)

    if uploaded_files:
        flash(f"Uploaded {len(uploaded_files)} photo(s) successfully!", "success")
    else:
        flash("No files uploaded.", "error")

    return redirect(url_for('gallery'))


@app.route('/gallery')
def gallery():
    """Display uploaded images"""
    image_names = os.listdir(app.config['UPLOAD_FOLDER'])
    image_names.sort(key=lambda x: os.path.getmtime(os.path.join(app.config['UPLOAD_FOLDER'], x)), reverse=True)
    return render_template('gallery.html', images=image_names)


@app.route('/delete/<filename>', methods=['POST'])
def delete_image(filename):
    """Delete a single image"""
    safe_filename = secure_filename(filename)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], safe_filename)
    if os.path.exists(file_path):
        os.remove(file_path)
        flash(f'Deleted "{filename}"', 'success')
    else:
        flash("File not found", "error")
    return redirect(url_for('gallery'))


@app.route('/delete-multiple', methods=['POST'])
def delete_multiple():
    """Delete multiple selected images"""
    selected = request.form.getlist('selected_images')
    deleted_count = 0

    for filename in selected:
        safe_filename = secure_filename(filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], safe_filename)
        if os.path.exists(file_path):
            os.remove(file_path)
            deleted_count += 1

    if deleted_count > 0:
        flash(f"Deleted {deleted_count} photo(s) successfully!", "success")
    else:
        flash("No files selected or found.", "error")

    return redirect(url_for('gallery'))


if __name__ == '__main__':
    app.run(debug=True)
