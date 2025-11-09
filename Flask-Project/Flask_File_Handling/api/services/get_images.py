from flask import *
import os
get_img_bp = Blueprint("get_images_route", __name__)


@get_img_bp.route("/api/files/", defaults={"index": None}, methods=["GET"])
@get_img_bp.route("/api/files/<int:index>", methods=["GET"])
def list_upload_files(index):
    upload_folder = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)
    
    files=[]
    for filename in os.listdir(upload_folder):
        file_url = url_for('get_images_route.upload_file', filename=filename)
        files.append({"name": filename, "url": file_url})
        
    if index is not None:
        if 0 <= index < len(files):
            return jsonify(files[index]), 200
        else:
            return jsonify({"error": "file out of range"}), 404
        
    return jsonify({
        "total":len(files),
        "files":files
    }), 200
    
    
@get_img_bp.route('/uploads/<filename>')
def upload_file(filename):
    upload_files = current_app.config['UPLOAD_FOLDER']
    return send_from_directory(upload_files, filename)
    
    
# @get_img_bp.route("/api/files/<int:index>", methods=["GET"])
# def get_files_by_index(index):
#     cur=os.getcwd()
#     os.chdir(f"{cur}/static/uploads")
#     if 0 < index < len(os.listdir()):
#         return jsonify(f"filename :uploads/{os.listdir()[index]}")
#     else:
#         return jsonify({"error": "file out of range"}), 404

# @get_img_bp.route("/api/files/<int:index>", methods=["GET"])
# def get_files_by_index(index):
#     cur = os.getcwd()
#     path = os.path.join(cur, "static", "uploads")  # ✅ Correct path join

#     if not os.path.exists(path):                    # ✅ Check if folder exists
#         return jsonify({"error": "uploads folder not found"}), 404

#     files = os.listdir(path)                        # ✅ Use absolute path instead of chdir

#     if 0 <= index < len(files):                     # ✅ Include index 0 and fix condition
#         return jsonify({"filename": f"uploads/{files[index]}"})
#     else:
#         return jsonify({"error": "file out of range"}), 404

