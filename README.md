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
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Create Sample CSV File

First, create a sample CSV file to understand the required format:

```bash
python dmca_automation.py --create-sample
```

This creates `sample_dmca_data.csv` with the required fields.

### 2. Prepare Your Data

Edit the CSV file with your actual DMCA data. The CSV should contain the following columns:

| Column | Description | Required |
|--------|-------------|----------|
| `copyright_holder` | Name of the copyright holder | Yes |
| `contact_email` | Contact email address | Yes |
| `infringing_url` | URL of the infringing content | Yes |
| `description` | Description of the copyrighted material | Yes |
| `original_work_url` | URL of the original work | Recommended |
| `good_faith_statement` | Good faith belief statement | Recommended |

### 3. Run the Automation

```bash
python dmca_automation.py your_dmca_data.csv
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
python dmca_automation.py [CSV_FILE] [OPTIONS]

Options:
  --headless         Run browser in headless mode (not recommended for review)
  --create-sample    Create a sample CSV file and exit
  -h, --help         Show help message
```

## CSV Format Example

```csv
copyright_holder,contact_email,infringing_url,description,original_work_url,good_faith_statement
"Your Company Name","legal@yourcompany.com","https://example.com/infringing","Description of copyrighted material","https://yourcompany.com/original","I have a good faith belief that the use of the material is not authorized"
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
