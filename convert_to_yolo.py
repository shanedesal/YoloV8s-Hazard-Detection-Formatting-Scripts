import os
import xml.etree.ElementTree as ET

# --- Configuration ---
# The class name you are looking for in the XML files.
CLASS_NAME = "pothole" 
# The class ID that will be used in the YOLO .txt files.
# In YOLO, class IDs start from 0. If you have more classes, you'd assign them different IDs (1, 2, 3...).
CLASS_ID = 2 

# Path to the folder containing the XML annotation files.
XML_ANNOTATIONS_PATH = r"C:\Users\shane\Downloads\archive-potholes\annotations"

# Path to the folder where the new YOLO .txt files will be saved.
# This folder will be created if it doesn't exist.
YOLO_OUTPUT_PATH = r"C:\Users\shane\Downloads\archive-potholes\annotations_yolo"
# --- End of Configuration ---


def convert_voc_to_yolo(xml_file_path, output_path):
    """
    Converts a single PASCAL VOC XML annotation file to a YOLO .txt format.

    Args:
        xml_file_path (str): The full path to the input XML file.
        output_path (str): The full path to save the output .txt file.
    """
    try:
        tree = ET.parse(xml_file_path)
        root = tree.getroot()

        # Get image dimensions
        size = root.find('size')
        if size is None:
            print(f"Warning: 'size' tag not found in {xml_file_path}. Skipping.")
            return

        img_width = int(size.find('width').text)
        img_height = int(size.find('height').text)

        yolo_annotations = []

        # Find all objects with the specified class name
        for obj in root.findall('object'):
            name = obj.find('name').text
            if name == CLASS_NAME:
                bndbox = obj.find('bndbox')
                if bndbox is None:
                    continue

                # Get absolute pixel coordinates
                xmin = int(bndbox.find('xmin').text)
                ymin = int(bndbox.find('ymin').text)
                xmax = int(bndbox.find('xmax').text)
                ymax = int(bndbox.find('ymax').text)

                # --- Conversion to YOLO format ---
                # 1. Calculate center coordinates
                x_center = (xmin + xmax) / 2.0
                y_center = (ymin + ymax) / 2.0

                # 2. Calculate box width and height
                box_width = xmax - xmin
                box_height = ymax - ymin

                # 3. Normalize values by image dimensions
                x_center_norm = x_center / img_width
                y_center_norm = y_center / img_height
                box_width_norm = box_width / img_width
                box_height_norm = box_height / img_height

                # Format the YOLO string
                yolo_annotations.append(
                    f"{CLASS_ID} {x_center_norm:.6f} {y_center_norm:.6f} {box_width_norm:.6f} {box_height_norm:.6f}"
                )

        # Write the annotations to the output file
        if yolo_annotations:
            with open(output_path, 'w') as f:
                f.write('\n'.join(yolo_annotations))
            print(f"Successfully converted {os.path.basename(xml_file_path)} -> {os.path.basename(output_path)}")

    except ET.ParseError:
        print(f"Error: Could not parse XML file: {xml_file_path}")
    except Exception as e:
        print(f"An unexpected error occurred processing {xml_file_path}: {e}")


def main():
    """
    Main function to run the conversion process.
    """
    # Create the output directory if it doesn't exist
    if not os.path.exists(YOLO_OUTPUT_PATH):
        os.makedirs(YOLO_OUTPUT_PATH)
        print(f"Created output directory: {YOLO_OUTPUT_PATH}")

    # Check if the annotations directory exists
    if not os.path.isdir(XML_ANNOTATIONS_PATH):
        print(f"Error: Annotation directory not found at '{XML_ANNOTATIONS_PATH}'")
        return

    # Get a list of all XML files in the directory
    xml_files = [f for f in os.listdir(XML_ANNOTATIONS_PATH) if f.endswith('.xml')]
    
    if not xml_files:
        print(f"No XML files found in '{XML_ANNOTATIONS_PATH}'.")
        return

    print(f"Found {len(xml_files)} XML files to convert.")

    # Process each XML file
    for xml_file in xml_files:
        xml_file_path = os.path.join(XML_ANNOTATIONS_PATH, xml_file)
        
        # Create the corresponding .txt output filename
        base_filename = os.path.splitext(xml_file)[0]
        output_txt_path = os.path.join(YOLO_OUTPUT_PATH, f"{base_filename}.txt")
        
        convert_voc_to_yolo(xml_file_path, output_txt_path)

    print("\nConversion process finished.")


if __name__ == "__main__":
    main()
