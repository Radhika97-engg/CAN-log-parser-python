# Function to extract all message IDs from the log file
def extract_ids(filepath):
    result_list = []  # Initialize an empty list to store extracted IDs
    with open(filepath, 'r') as file:
        for line in file:
            if "ID:" in line:  
                parts = line.strip().split("ID:")  # Split line at 'ID:' to isolate the value
                if len(parts) > 1:
                    result_list.append(parts[1])  # Append the ID (second part) to the result list
    return result_list  

# Function to parse the log file and return a dictionary: {ID: [data bytes]}
def parse_log_to_dict(filepath):
    result_dict = {}  # Initialize an empty dictionary to hold parsed data
    with open(filepath, 'r') as file:
        for line in file:
            # Only process lines that contain both ID and DATA
            if "ID:" in line and "DATA:" in line:
                parts = line.strip().split()  # Split the line into individual words
                if len(parts) > 1:
                    message_ID = parts[1]  # Extract the message ID (second element)
                    data_bytes = parts[3:]  # Extract all data bytes starting from the fourth element
                    # If the ID is not already in the dictionary, create a new list
                    if message_ID not in result_dict:
                        result_dict[message_ID] = []
                    # Append the list of data bytes to the dictionary under the correct ID
                    result_dict[message_ID].append(data_bytes)
    return result_dict  # Return the complete dictionary of parsed CAN messages


# Function to filter all log lines by a specific ID and return matching entries
def filter_by_id(filepath, ID):
    result_list = []  # Initialize an empty list for filtered results
    with open(filepath, 'r') as file:
        for line in file:
            # Only consider lines that contain both ID and DATA
            if "ID:" in line and "DATA: " in line:
                parts = line.strip().split()  # Split the line into parts
                # If the line is valid and the ID matches the one provided
                if len(parts) > 1 and parts[1] == ID:
                    result_list.append(line.strip())  # Add the entire line to the results
    return result_list  # Return all lines matching the given ID
