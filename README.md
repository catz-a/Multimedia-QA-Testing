# QA Scripting

A command-line tool to parse QA data from Excel files into a MongoDB database and query bugs by various criteria.

## Description

This script allows QA teams to import test result spreadsheets into a local MongoDB database and run targeted queries — filtering by tester, repeatability, severity (blockers), date, or a combination of criteria. Results are exported as CSV files.

## Requirements

- Python 3.10+
- MongoDB running locally on `mongodb://localhost:27017/`

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/qa-scripting.git
   cd qa-scripting
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Ensure MongoDB is running locally before executing the script.

## Usage

### Import Excel files into the database

```bash
python qaScripting.py --fill file1.xlsx file2.xlsx
```

### Query by tester name

```bash
python qaScripting.py --user "John"
```

### Query repeatable bugs

```bash
python qaScripting.py --repeatable "Yes"
```

### Query blocker bugs

```bash
python qaScripting.py --blocker "Yes"
```

### Query repeatable AND blocker bugs

```bash
python qaScripting.py --repeat_blocker "Yes" "Yes"
```

### Query bugs by date

```bash
python qaScripting.py --date "2025-10-15"
```

### Verbose flags

| Flag        | Description                          |
|-------------|--------------------------------------|
| `--verbose` | Print all matching records           |
| `--v`       | Print count of matching records      |

Verbose flags can be combined with any query argument:

```bash
python qaScripting.py --user "John" --verbose
python qaScripting.py --blocker "Yes" --v
```

## Output Files

| File                   | Description                                   |
|------------------------|-----------------------------------------------|
| `kevDawg.csv`          | Results from `--user` query                   |
| `repeatableBugs.csv`   | Results from `--repeatable` query             |
| `blockerBugs.csv`      | Results from `--blocker` query                |
| `rnbBugs.csv`          | Results from `--repeat_blocker` query         |
| `bugsReportedOnDate.csv` | Results from `--date` query               |

## Author

Alfredo Catzin
