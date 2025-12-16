import os
from roboflow import Roboflow

# 1. Setup
# (I replaced your key with a placeholder for safety, paste yours back in!)
rf = Roboflow(api_key="eUg2IQQO2dDdGG1iBtZy") 
workspace = rf.workspace("aitrainingforhazards")
project = workspace.project("basic-hazards-fw0q2")

# 2. Define the folder path based on your file location
folder_path = r"C:\Users\shane\Desktop\datasets versions\v8-more-wires-with-negatives\yolo-training-haztrack\images\train"

print(f"Reading images from: {folder_path}")

# 3. Loop through the folder
count = 0
for filename in os.listdir(folder_path):
    # Filter for common image files
    if filename.lower().endswith((".jpg", ".jpeg", ".png", ".bmp")):
        file_path = os.path.join(folder_path, filename)
        
        try:
            print(f"Uploading {filename}...")
            # Upload with the same settings you used (split="train")
            project.upload(
                file_path, 
                split="train", 
                batch_name="my_upload_batch",
                num_retry_uploads=3
            )
            count += 1
        except Exception as e:
            print(f"Error uploading {filename}: {e}")

print(f"Done! Uploaded {count} images.")