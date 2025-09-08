# main.py

from logparser import extract_ids, parse_log_to_dict, filter_by_id

file_path = "C:/Users/16476/OneDrive/Desktop/M_and_P/sample_log.txt"

# 1. Extract IDs
ids = extract_ids(file_path)
print("\nExtracted_IDs:\n")
for data in ids:
    print(f"{data}")

# 2. Parsed Dictionary
log_dict = parse_log_to_dict(file_path)
print("\nParsed Log Dictionary:\n")
for message_id, data_bytes in log_dict.items():
    print(f"{message_id}:{data_bytes}")

# 3. Filter by Specific ID
filtered_id = filter_by_id(file_path, "0x101")
print("\nFiltered by ID(0x101):\n")
for data_entry in filtered_id:
    print(f"{data_entry}")
