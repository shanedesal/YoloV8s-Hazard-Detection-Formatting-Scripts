import os

# ================= CONFIGURATION =================
# 1. Path to your text labels
LABEL_FOLDER = r"C:\Users\shane\Desktop\CVAT upload\v8-more-wires-with-negatives\yolo-training-haztrack\obj_train_data"

# 2. Path to your local images 
# (The script needs this to check which extension belongs to which file)
IMAGE_FOLDER = r"C:\Users\shane\Desktop\datasets versions\v8-more-wires-with-negatives\yolo-training-haztrack\images\train"

# 3. The path prefix CVAT expects inside the zip (Do not change)
PREFIX = "data/obj/"

# 4. Allowed extensions to look for
VALID_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}
# =================================================

def generate_train_txt():
    output_filename = "train.txt"
    
    # Check if folders exist
    if not os.path.exists(LABEL_FOLDER) or not os.path.exists(IMAGE_FOLDER):
        print(f"Error: Make sure both '{LABEL_FOLDER}' and '{IMAGE_FOLDER}' folders exist.")
        return

    count = 0
    missing_images = []

    with open(output_filename, 'w') as outfile:
        # Get list of label files
        label_files = os.listdir(LABEL_FOLDER)
        
        for file in label_files:
            if file.endswith(".txt") and file != "classes.txt":
                
                # Get the filename without extension (e.g., "photo1" from "photo1.txt")
                name_no_ext = os.path.splitext(file)[0]
                
                # Find the matching image in the image folder
                found_extension = None
                
                for ext in VALID_EXTENSIONS:
                    # Check if "images/photo1.png" exists
                    potential_image_path = os.path.join(IMAGE_FOLDER, name_no_ext + ext)
                    
                    if os.path.exists(potential_image_path):
                        found_extension = ext
                        break
                
                if found_extension:
                    # Success: Write the line with the correct extension
                    # Example: data/obj/photo1.png
                    line = f"{PREFIX}{name_no_ext}{found_extension}\n"
                    outfile.write(line)
                    count += 1
                else:
                    # Error: We have a label, but no matching image found
                    missing_images.append(file)
    
    print(f"Done! Generated '{output_filename}' with {count} entries.")
    
    if missing_images:
        print(f"\nWARNING: {len(missing_images)} label files were skipped because no matching image was found in '{IMAGE_FOLDER}':")
        for missed in missing_images[:5]: # Show first 5 errors
            print(f"- {missed}")
        if len(missing_images) > 5: print("...and others.")

if __name__ == "__main__":
    generate_train_txt()