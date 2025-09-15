import os
import shutil

def organize_files(folder_path):
    file_types = {"Images": [".jpg", ".jpeg", ".png", ".gif"],"Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],"Videos": [".mp4", ".mkv", ".avi"],"Music": [".mp3", ".wav"],}

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            moved = False
            for folder, extensions in file_types.items():
                if filename.lower().endswith(tuple(extensions)):
                    new_folder = os.path.join(folder_path, folder)
                    os.makedirs(new_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(new_folder, filename))
                    moved = True
                    break
            if not moved:
                other_folder = os.path.join(folder_path, "Others")
                os.makedirs(other_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(other_folder, filename))

if __name__ == "__main__":
    folder = input("Enter the folder path: ")
    organize_files(folder)
    print("Files organized successfully!")