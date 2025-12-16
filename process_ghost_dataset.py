import os
import shutil

def process_dataset(dataset_path):
    """
    Processes a dataset by matching images and labels, renaming them,
    and updating the class labels.

    Args:
        dataset_path (str): The path to the training data directory, 
                              which should contain 'images' and 'labels' subdirectories.
    """
    images_dir = os.path.join(dataset_path, 'images')
    labels_dir = os.path.join(dataset_path, 'labels')

    if not os.path.isdir(images_dir):
        print(f"Error: 'images' directory not found in '{dataset_path}'")
        return
    if not os.path.isdir(labels_dir):
        print(f"Error: 'labels' directory not found in '{dataset_path}'")
        return

    # Get all image files (jpg, jpeg, png)
    image_files = sorted([f for f in os.listdir(images_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])

    print(f"Found {len(image_files)} images.")

    # --- 1. Find matching image-label pairs ---
    image_label_pairs = []
    unmatched_labels = set(os.listdir(labels_dir))

    for img_file in image_files:
        base_name, _ = os.path.splitext(img_file)
        label_file = base_name + '.txt'
        if os.path.exists(os.path.join(labels_dir, label_file)):
            image_label_pairs.append((img_file, label_file))
            if label_file in unmatched_labels:
                unmatched_labels.remove(label_file)
        else:
            print(f"Warning: No matching label for image '{img_file}'")

    if unmatched_labels:
        for label_file in unmatched_labels:
            print(f"Warning: No matching image for label '{label_file}'")
            
    print(f"Found {len(image_label_pairs)} matching image-label pairs.")

    # --- 2 & 3. Rename files and update labels ---
    new_name_counter = 1
    for img_file, label_file in image_label_pairs:
        
        # Define new names
        new_base_name = f"additional-images-for-wires-{new_name_counter}"
        img_ext = os.path.splitext(img_file)[1]
        new_img_file = new_base_name + img_ext
        new_label_file = new_base_name + '.txt'

        old_img_path = os.path.join(images_dir, img_file)
        old_label_path = os.path.join(labels_dir, label_file)
        new_img_path = os.path.join(images_dir, new_img_file)
        new_label_path = os.path.join(labels_dir, new_label_file)

        # Update label file content
        try:
            with open(old_label_path, 'r') as f:
                lines = f.readlines()
            
            updated_lines = []
            for line in lines:
                parts = line.strip().split()
                if len(parts) >= 5:
                    # Change class_id to 1
                    parts[0] = '1'
                    updated_lines.append(' '.join(parts) + '\n')
            
            with open(new_label_path, 'w') as f:
                f.writelines(updated_lines)

        except Exception as e:
            print(f"Error processing label file {label_file}: {e}")
            continue

        # Rename image file
        try:
            shutil.move(old_img_path, new_img_path)
        except Exception as e:
            print(f"Error renaming image file {img_file}: {e}")
            # If image renaming fails, we should probably remove the new label file
            if os.path.exists(new_label_path):
                os.remove(new_label_path)
            continue
            
        # Remove old label file
        try:
            os.remove(old_label_path)
        except OSError as e:
            print(f"Error removing old label file {old_label_path}: {e}")


        print(f"Processed and renamed '{img_file}' -> '{new_img_file}'")
        new_name_counter += 1

    print("\nProcessing complete.")


if __name__ == '__main__':
    # The directory containing 'images' and 'labels' folders
    dataset_directory = r"C:\Users\shane\Downloads\ghost02.v1i.yolov8\train"
    
    process_dataset(dataset_directory)
