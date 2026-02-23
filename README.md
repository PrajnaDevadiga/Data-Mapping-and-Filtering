# Data Mapping and Filtering Tool

## Overview

This project provides a Python script that filters and maps data from a reference Excel file based on lookup keys present in a raw CSV file. The tool extracts matching rows from the reference dataset and generates a mapped output CSV file.

## User Story

**As a developer**, I want to filter rows from a reference Excel file based on values present in a raw_data file so that I can generate a mapped output dataset.

## Features

- ✅ Matches lookup keys from raw data with reference Excel file
- ✅ Extracts complete rows from reference data for matched keys
- ✅ Automatically handles duplicate lookup keys (ensures unique output)
- ✅ Preserves all columns from the reference Excel sheet
- ✅ Provides detailed progress messages and error handling
- ✅ Warns about unmatched lookup keys

## Requirements

- Python 3.6 or higher
- pandas library
- openpyxl library (for reading Excel files)

## Installation

Install the required dependencies using pip:

```bash
pip install pandas openpyxl
```

Or install from requirements file (if provided):

```bash
pip install -r requirements.txt
```

## File Structure

```
User Story7/
├── raw_data.csv              # Input file with lookup keys
├── reference_data.xlsx        # Reference Excel file with master data
├── data_mapping.py           # Main Python script
├── mapped_output.csv         # Generated output file (created after running script)
└── README.md                 # This file
```

## Input Files

### raw_data.csv
Contains sample records with a `lookup_key` column that serves as the identifier for matching.

**Expected columns:**
- `lookup_key`: Unique identifier used for matching
- Additional columns (optional): `requested_by`, `request_date`, `priority`, `notes`, etc.

### reference_data.xlsx
Contains a master list with detailed information for a wide range of values.

**Expected columns:**
- `lookup_key`: Identifier column used for matching
- Additional columns: `project_name`, `location`, `status`, `capacity_mw`, `date_added`, etc.

## Usage

### Basic Usage

Simply run the script from the project directory:

```bash
python data_mapping.py
```

The script will:
1. Read `raw_data.csv` and extract unique lookup keys
2. Read `reference_data.xlsx`
3. Match lookup keys and filter matching rows
4. Generate `mapped_output.csv` with the results

### Programmatic Usage

You can also import and use the `map_data` function in your own code:

```python
from data_mapping import map_data

# Define custom paths
raw_data_path = "path/to/raw_data.csv"
reference_data_path = "path/to/reference_data.xlsx"
output_path = "path/to/output.csv"

# Execute mapping
result_df = map_data(raw_data_path, reference_data_path, output_path)
```

## Output

### mapped_output.csv

The output file contains:
- **All columns** from the reference Excel sheet
- **Only rows** that match lookup keys from the raw data
- **No duplicates** (each lookup key appears only once)
- **Sorted** by lookup_key for consistent output

**Example output structure:**
```csv
lookup_key,project_name,location,status,capacity_mw,date_added
AA105,WindPlus,Oregon,Active,45,2024-08-12
AA123,HydroFlow,Kansas,Pending,99,2023-10-02
AA182,WindX,Nevada,Pending,50,2022-12-25
...
```

## How It Works

1. **Read Raw Data**: The script reads `raw_data.csv` and extracts all unique values from the `lookup_key` column.

2. **Read Reference Data**: The script reads `reference_data.xlsx` which contains the master dataset.

3. **Filter Matching Rows**: For each lookup key in the raw data, the script finds corresponding rows in the reference data.

4. **Remove Duplicates**: If multiple rows match the same lookup key (or if raw data has duplicates), only the first match is kept.

5. **Generate Output**: All matched rows are combined and written to `mapped_output.csv`.

## Example Output

When you run the script, you'll see output like this:

```
Reading raw data from: C:\UnifyCX Internship\User Story7\raw_data.csv
Found 100 unique lookup keys in raw data
Reading reference data from: C:\UnifyCX Internship\User Story7\reference_data.xlsx
Reference data contains 150 rows
Filtering reference data for matching lookup keys...
Found 100 matching rows

Writing mapped output to: C:\UnifyCX Internship\User Story7\mapped_output.csv

Success! Generated mapped_output.csv with 100 rows
Output contains columns: lookup_key, project_name, location, status, capacity_mw, date_added
```

## Acceptance Criteria

✅ **The script only fetches rows that have matching values from the raw dataset**
- Only lookup keys present in raw_data.csv are included in the output

✅ **The output file contains all columns from the reference Excel sheet**
- All columns from reference_data.xlsx are preserved in mapped_output.csv

✅ **The number of rows in the output corresponds to the number of matching values**
- Output contains exactly one row per unique lookup key from raw data

✅ **Ensure no duplicates if the raw data has repeated values**
- Duplicate lookup keys in raw data are handled by extracting unique values
- Duplicate rows in reference data are handled by keeping only the first match

## Error Handling

The script includes comprehensive error handling:

- **File Not Found**: Clear error message if input files are missing
- **Missing Column**: Validates that `lookup_key` column exists in both files
- **Unmatched Keys**: Warns if any lookup keys from raw data don't exist in reference data
- **General Errors**: Catches and reports any unexpected errors

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError: No module named 'pandas'**
   - Solution: Install pandas: `pip install pandas openpyxl`

2. **FileNotFoundError**
   - Solution: Ensure `raw_data.csv` and `reference_data.xlsx` are in the same directory as the script

3. **KeyError: 'lookup_key'**
   - Solution: Verify that both input files contain a column named `lookup_key`

4. **Empty output file**
   - Solution: Check that lookup keys in raw_data.csv actually exist in reference_data.xlsx

