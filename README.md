# CAN Log Parser (Python)

A modular CAN log parser script that reads raw CAN log files and extracts message IDs, data bytes, and formats them for further analysis.

---

## File Structure

```
CAN-log-parser-python/
│
├── main.py                  # Main script to execute parsing
├── sample_log.txt           # Example input file
├── README.md                # Project documentation
├── logparser/               # Module folder
│   ├── __init__.py
│   └── parser_module.py     # Parsing logic lives here
└── .gitignore
```

---

## Example Input (`sample_log.txt`)

```
ID: 0x101 DATA: 10 20 30 40 50 60 70 80
ID: 0x102 DATA: AA BB CC DD EE FF 00 11
ID: 0x101 DATA: 12 34 56 78 9A BC DE F0
```

---

## How to Run

```bash
python main.py
```

---

## Relevance

This simulates real-world CAN log parsing workflows used in:

- Embedded System Validation  
- Automotive Software QA  
- Diagnostic Log Analysis  
- Data Filtering for Signal Monitoring

---

## Highlights

- Clean modular structure using `parser_module.py`
- Easy to extend for DBC file parsing or CAN FD logs
- Can be connected to signal analysis tools (Python Pandas, Matplotlib)
- Designed to be beginner-friendly and recruiter-facing

---

## Author

[Radhika Ravindran](https://www.linkedin.com/in/radhikaravindran/)  
GitHub: [Radhika97-engg](https://github.com/Radhika97-engg)

