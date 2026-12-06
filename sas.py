import re
import json
import os

def extract_sas_blocks_from_file(file_path, main_output_json):
    # Define regex patterns for different SAS code blocks
    patterns = {
        "proc_sql": re.compile(r'(?i)(proc\s+sql;.*?quit;)', re.DOTALL),
        "proc_sql_noprint": re.compile(r'(?i)(proc\s+sql\s+noprint;.*?quit;)', re.DOTALL),
        "data_step": re.compile(r'(?i)(data\s+\w+;.*?run;)', re.DOTALL),
        "proc_means": re.compile(r'(?i)(proc\s+means\s+data=.*?;.*?run;)', re.DOTALL),
        "proc_print": re.compile(r'(?i)(proc\s+print\s+data=.*?;.*?run;)', re.DOTALL),
        "proc_freq": re.compile(r'(?i)(proc\s+freq\s+data=.*?;.*?run;)', re.DOTALL),
        "proc_transpose": re.compile(r'(?i)(proc\s+transpose\s+data=.*?;.*?run;)', re.DOTALL),
    }

    # Define regex for macro block capturing everything from %macro to %mend
    macro_pattern = r'(?i)(%macro\s+\w+.*?%mend\s+\w+;)'  # Match entire macro block

    # Initialize list to store extracted blocks
    extracted_blocks = []
    macro_content = None

    # Read the SAS script from the provided file path
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except Exception as e:
        print(f"Error reading the file: {e}")
        return None

    # Find and store the entire macro block (starting with %macro and ending with %mend)
    macro_matches = re.findall(macro_pattern, content, re.DOTALL)
    if macro_matches:
        for idx, macro in enumerate(macro_matches):
            # Save each macro content into its own JSON file
            macro_name_match = re.search(r'(?i)%macro\s+(\w+)', macro)
            if macro_name_match:
                macro_name = macro_name_match.group(1)
                macro_json_path = os.path.join(os.path.dirname(main_output_json), f"{macro_name}_macro.json")
                with open(macro_json_path, 'w', encoding='utf-8') as macro_json_file:
                    json.dump({"macro": macro.strip()}, macro_json_file, indent=4)
                print(f"Macro content saved to {macro_json_path}")
    
    # Extract other blocks (non-macro)
    for key, pattern in patterns.items():
        matches = pattern.findall(content)
        for match in matches:
            extracted_blocks.append({key: match.strip()})

    # Save the extracted non-macro blocks to the main JSON file
    try:
        with open(main_output_json, 'w', encoding='utf-8') as json_file:
            json.dump(extracted_blocks, json_file, indent=4)
        print(f"Extracted non-macro SAS blocks saved to {main_output_json}")
    except Exception as e:
        print(f"Error writing to the output file: {e}")

    return extracted_blocks

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Split a SAS program into PROC/DATA/macro blocks and save them as JSON.")
    parser.add_argument("sas_file", help="Path to the .sas file to read")
    parser.add_argument("output_json", help="Path of the JSON file to write (macros are saved next to it)")
    args = parser.parse_args()
    extract_sas_blocks_from_file(args.sas_file, args.output_json)
