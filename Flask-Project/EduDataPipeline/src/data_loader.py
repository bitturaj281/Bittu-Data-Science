import os, pandas as pd
from src.extensions import db
from src.models import Student
from src.logger import logger
from flask import current_app

def upsert_from_df(df):
    count = 0
    try:
        for rec in df.to_dict(orient='records'):
            email = rec.get('email')
            if not email:
                continue
            student = Student.query.filter_by(email=email).first()
            if not student:
                student = Student(email=email)
            student.name = rec.get('name')
            age_val = rec.get('age')
            try:
                student.age = int(age_val) if age_val not in (None, '', float('nan')) else None
            except Exception:
                student.age = None
            student.department = rec.get('department')
            student.grade = rec.get('grade')
            db.session.add(student)
            count += 1
        db.session.commit()
        logger.info(f'Upserted {count} rows via ORM')
        return count
    except Exception as e:
        db.session.rollback()
        logger.error(f'Upsert error: {e}')
        raise

def export_to_csv():
    rows = Student.query.all()
    data = [r.to_dict() for r in rows]
    df = pd.DataFrame(data)
    csv_folder = current_app.config.get('CSV_FOLDER', 'data')
    os.makedirs(csv_folder, exist_ok=True)
    path = os.path.join(csv_folder, 'students.csv')
    df.to_csv(path, index=False)
    logger.info(f'Exported {len(df)} rows to {path}')
    return path
