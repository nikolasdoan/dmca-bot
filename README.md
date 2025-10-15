# Google DMCA Form Automation Tool

A semi-automated tool to fill Google DMCA takedown forms with CSV data. The tool fills the form automatically but requires manual confirmation before submission for legal compliance.

## Features

- 🚀 Automated form filling from CSV data
- 🛡️ Manual confirmation workflow for legal compliance
- 🌐 Chrome browser automation
- 📊 CSV data processing
- ⚡ Batch processing support
- 🔧 Configurable field mappings

## Prerequisites

1. **Python 3.7+** installed on your system
2. **Google Chrome** browser installed
3. **ChromeDriver** (automatically managed by the tool)

## Installation

1. Clone or download this repository
2. Create a virtual environment (recommended):
   ```bash
   python -m venv dmca_env
   source dmca_env/bin/activate  # On Windows: dmca_env\Scripts\activate
   ```
3. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Chrome Profile Setup (Recommended)

For better authentication management, use your Chrome profile:

```bash
# Find available Chrome profiles
python find_chrome_profiles.py

# Use a specific profile
python dmca_with_auth.py demo_dmca_data.csv --chrome-profile "Default"
```

### 2. Prepare Your Data

The CSV should contain the following columns:

| Column | Description | Required |
|--------|-------------|----------|
| `first_name` | Your first name | Yes |
| `last_name` | Your last name | Yes |
| `company_name` | Company name (optional) | No |
| `work_description` | Description of the copyrighted material | Yes |
| `live_event_no` | Set to "true" for live events, leave empty otherwise | No |
| `authorized_example_urls` | URL of the original work | Yes |
| `infringing_urls` | URL of the infringing content | Yes |
| `signature` | Your full name for signature | Yes |

### 3. Run the Automation

```bash
# Basic usage
python dmca_with_auth.py your_dmca_data.csv

# With Chrome profile
python dmca_with_auth.py your_dmca_data.csv --chrome-profile "Default"

# Headless mode (not recommended for review)
python dmca_with_auth.py your_dmca_data.csv --headless
```

### 4. Manual Review Process

The tool will:
1. Fill the form automatically with your data
2. Wait for your manual review
3. Provide options:
   - Press **ENTER**: Submit the form
   - Type **'quit'**: Exit without submitting
   - Type **'continue'**: Move to next record

## Command Line Options

```bash
python dmca_with_auth.py [CSV_FILE] [OPTIONS]

Options:
  --headless         Run browser in headless mode (not recommended for review)
  --chrome-profile   Chrome profile name to use (e.g., "Profile 1", "Default")
  -h, --help         Show help message
```

## CSV Format Example

```csv
first_name,last_name,company_name,work_description,live_event_no,authorized_example_urls,infringing_urls,signature
"John","Smith","Your Company Name","Description of copyrighted material","true","https://yourcompany.com/original","https://example.com/infringing","John Smith"
```

## Important Legal Considerations

⚠️ **DISCLAIMER**: This tool is for educational and efficiency purposes only. 

- **Legal Review**: Always consult with legal counsel before submitting DMCA takedown requests
- **Accuracy**: Ensure all information is accurate and complete
- **Terms of Service**: Be aware that automated submissions may violate Google's terms of service
- **Good Faith**: Only submit requests for legitimate copyright violations
- **False Claims**: False DMCA claims can result in legal consequences

## Troubleshooting

### ChromeDriver Issues
If you encounter ChromeDriver issues, the tool will attempt to manage it automatically. If problems persist:

1. Ensure Google Chrome is installed and up to date
2. Check that your system has internet access for automatic driver downloads

### Form Field Mapping
The tool uses CSS selectors to identify form fields. If the Google form structure changes, you may need to update the field mappings in the `field_mappings` dictionary in the code.

### Common Issues
- **Timeout errors**: The form may be loading slowly; try running again
- **Field not found**: Google may have updated the form structure
- **Permission denied**: Ensure you have write permissions for the CSV file

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Ensure your CSV format matches the required structure
3. Verify that Google Chrome is installed and accessible

## License

This tool is provided as-is for educational purposes. Use at your own risk and ensure compliance with all applicable laws and terms of service.
