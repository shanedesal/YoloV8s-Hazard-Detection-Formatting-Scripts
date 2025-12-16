import os

def update_yolo_class_ids(directory_path, old_class_id, new_class_id):
    """
    Updates the class ID in YOLO v8 annotation files.

    Args:
        directory_path (str): The path to the folder containing the .txt label files.
        old_class_id (int): The class ID to be replaced.
        new_class_id (int): The new class ID.
    """
    if not os.path.isdir(directory_path):
        print(f"Error: Directory not found at '{directory_path}'")
        return

    file_count = 0
    for filename in os.listdir(directory_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(directory_path, filename)
            
            try:
                with open(file_path, 'r') as f:
                    lines = f.readlines()

                updated_lines = []
                is_modified = False
                for line in lines:
                    parts = line.strip().split()
                    if parts and int(parts[0]) == old_class_id:
                        parts[0] = str(new_class_id)
                        updated_lines.append(" ".join(parts) + "\n")
                        is_modified = True
                    else:
                        updated_lines.append(line)
                
                if is_modified:
                    with open(file_path, 'w') as f:
                        f.writelines(updated_lines)
                    print(f"Updated: {filename}")
                    file_count += 1

            except Exception as e:
                print(f"Error processing file {filename}: {e}")

    print(f"\nProcessing complete. Updated {file_count} files.")

if __name__ == "__main__":
    # --- Configuration ---
    # The directory containing your .txt label files
    labels_directory = r"C:\Users\shane\Downloads\My First Project.v1i.yolov8\train\labels"
    
    # The class ID you want to change
    class_id_to_find = 0
    
    # The new class ID you want to set
    class_id_to_set = 1
    # -------------------

    update_yolo_class_ids(labels_directory, class_id_to_find, class_id_to_set)