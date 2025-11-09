import os
from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from src.extensions import db
from src.data_ingestion import load_csv
from src.data_validation import validate_data
from src.data_loader import upsert_from_df, export_to_csv
from src.logger import logger

app = Flask(__name__, template_folder='templates', static_folder=None)
app.secret_key = "this_is_secret_key"

# ✅ Hardcoded DB configuration (ORM)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://flask_user:flask123@localhost/studentdb'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['CSV_FOLDER'] = 'data'

db.init_app(app)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files.get('file')
        if not file or file.filename == '':
            flash('No file selected', 'error')
            return redirect(url_for('upload'))

        save_path = os.path.join(app.config['CSV_FOLDER'], file.filename)
        file.save(save_path)

        try:
            df = load_csv(save_path)
            df = validate_data(df)
            with app.app_context():
                upsert_from_df(df)
                export_to_csv()
            flash('✅ File processed and data loaded successfully!', 'success')
            return redirect(url_for('view_data'))
        except Exception as e:
            logger.error(f'Upload failed: {e}')
            flash(f'❌ Error: {e}', 'error')
            return redirect(url_for('upload'))

    return render_template('upload.html')


@app.route('/view')
def view_data():
    from src.models import Student
    with app.app_context():
        students = Student.query.all()
    return render_template('view.html', students=students)


@app.route('/download')
def download_csv():
    path = os.path.join(app.config['CSV_FOLDER'], 'students.csv')
    if os.path.exists(path):
        return send_file(path, as_attachment=True)
    return 'CSV not found', 404


# ✅ Main entry point
if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    url = "http://127.0.0.1:5000/"
    print("\n🚀 Flask app is starting...\n")
    print(f"👉 Open your browser manually at: {url}\n")
    print("📌 Press CTRL+C to stop the server anytime.\n")

    app.run(debug=True)
