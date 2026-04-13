import zipfile
import os

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
ZIP_NAME = "email_creator.zip"

INCLUDE = [
    "main.py",
    "inbox_reader.py",
    "requirements.txt",
    "README.txt",
    "zip_project.py",
]

def main():
    output_folder = os.path.join(PROJECT_DIR, "output")
    zip_path = os.path.join(PROJECT_DIR, ZIP_NAME)

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for filename in INCLUDE:
            filepath = os.path.join(PROJECT_DIR, filename)
            if os.path.isfile(filepath):
                zf.write(filepath, os.path.join("email_creator", filename))
                print(f"[+] {filename}")

        if os.path.isdir(output_folder):
            for root, _, files in os.walk(output_folder):
                for f in files:
                    full = os.path.join(root, f)
                    arcname = os.path.join("email_creator", "output", f)
                    zf.write(full, arcname)
                    print(f"[+] output/{f}")

    print(f"\n[✓] Empaquetado en: {zip_path}")

if __name__ == "__main__":
    main()