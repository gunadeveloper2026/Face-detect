from deepface import DeepFace
import os

DATASET_PATH = "static/employees"

# Load all employee embeddings once
employee_db = []

def load_faces():
    global employee_db

    for file in os.listdir(DATASET_PATH):
        path = os.path.join(DATASET_PATH, file)

        embedding = DeepFace.represent(
            img_path=path,
            model_name="Facenet512",
            enforce_detection=False
        )[0]["embedding"]

        employee_db.append({
            "name": file.split(".")[0],
            "embedding": embedding
        })