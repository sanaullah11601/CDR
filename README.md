# CDR Management System

A web-based application for managing Call Data Records (CDR) across multiple telecom networks: Jazz, Telenor, Zong, and Ufone.

## Features

✅ **Multi-Network Support** - Separate interfaces for Jazz, Telenor, Zong, and Ufone  
✅ **File Upload** - Upload CSV and Excel files (.csv, .xlsx, .xls)  
✅ **Automatic Data Parsing** - Automatically parse and insert data into the correct database table  
✅ **Data Display** - View all uploaded records in formatted tables  
✅ **Data Management** - Refresh and clear data with single clicks  
✅ **Drag & Drop** - Drag files directly onto upload area  
✅ **Responsive Design** - Works on desktop and mobile devices  

## Tech Stack

- **Backend**: Python (Flask)
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: MySQL
- **File Processing**: Pandas, OpenPyXL

## Project Structure

```
ai_taske/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── database.sql          # Database schema
├── README.md             # This file
├── uploads/              # Uploaded files storage
├── templates/
│   ├── index.html        # Home page
│   └── network.html      # Network-specific pages
└── static/
    ├── css/
    │   └── style.css     # Styling
    └── js/
        └── script.js     # Client-side functionality
```

## Installation

### 1. Prerequisites
- Python 3.7 or higher
- MySQL Server
- pip (Python package manager)

### 2. Clone/Download Repository
```bash
cd ai_taske
```

### 3. Install Database
```bash
mysql -u root -p < database.sql
```

### 4. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Database (if needed)
Edit `app.py` line ~29 to update MySQL credentials:
```python
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'YOUR_PASSWORD',  # Update here
    'database': 'cdr'
}
```

## Running the Application

1. Start the Flask development server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Select a network (Jazz, Telenor, Zong, or Ufone)

4. Upload a CSV or Excel file with CDR data

## File Format Requirements

Your CSV or Excel file should contain the following columns:
- `calling_party_number` - Calling number
- `called_party_number` - Called number
- `call_date_and_time` - Call datetime (YYYY-MM-DD HH:MM:SS)
- `call_duration` - Duration in seconds
- `call_type` - Type: voice_in, voice_out, sms_in, sms_out
- `call_disposition` - Call status
- `imei_number` - Device IMEI
- `location` - Call location

### Example CSV:
```csv
calling_party_number,called_party_number,call_date_and_time,call_duration,call_type,call_disposition,imei_number,location
03001234567,03009876543,2024-04-20 10:30:00,120,voice_out,answered,123456789012345,Karachi
03009876543,03001234567,2024-04-20 10:31:00,85,voice_in,answered,987654321098765,Lahore
```

## API Endpoints

### Upload File
- **POST** `/upload`
- Upload file and insert data into corresponding table
- Returns: Success status, inserted count, and updated data

### Get Data
- **GET** `/get_data/<table_name>`
- Retrieve all records from a specific network table
- Parameters: `table_name` - jazz, telenor, zong, or ufone

### Clear Table
- **POST** `/clear_table/<table_name>`
- Delete all records from a specific network table
- Parameters: `table_name` - jazz, telenor, zong, or ufone

## Pages

### Home Page (`/`)
- Welcome page with network selection cards
- Quick access to all four networks
- System information

### Network Pages
- `/jazz` - Jazz network CDR management
- `/telenor` - Telenor network CDR management
- `/zong` - Zong network CDR management
- `/ufone` - Ufone network CDR management

Each network page includes:
- File upload form
- Record counter
- Data table with all uploaded records
- Refresh and Clear buttons

## Features in Detail

### File Upload
- Supports CSV and Excel formats
- Drag & drop support
- File size limit: 16MB
- Real-time upload progress
- Status notifications

### Data Display
- Sortable, paginated table view
- Shows all CDR columns
- Records displayed in reverse chronological order
- Responsive design

### Data Management
- **Refresh**: Reload data from database
- **Clear All**: Delete all records from the table
- Confirmation dialogs to prevent accidental deletion

## Troubleshooting

### MySQL Connection Error
- Verify MySQL is running: `mysql -u root -p`
- Check username and password in `app.py`
- Ensure database `cdr` is created

### File Upload Fails
- Check file format (must be CSV or Excel)
- Verify file size is under 16MB
- Ensure column names match the expected format
- Check file encoding (use UTF-8)

### No Records Display
- Verify data was inserted successfully
- Check the upload status message
- Refresh the page
- Check database directly: `SELECT * FROM jazz;`

### Port Already in Use
- Change port in `app.py` line ~248: `app.run(port=5001)`
- Or kill the process using the port

## Browser Support

- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance Tips

1. **Large Files**: Split very large files into multiple uploads
2. **Database**: Consider adding indexes for frequently queried columns
3. **Auto-refresh**: Disable auto-refresh for low-bandwidth connections

## Security Considerations

- File upload validation is implemented
- SQL injection protection via parameterized queries
- File size limits to prevent DoS
- Consider adding authentication for production

## Future Enhancements

- User authentication and authorization
- Data export functionality (CSV, PDF)
- Advanced filtering and search
- Data visualization and analytics
- Batch processing
- API rate limiting
- File processing history

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions, check the console logs in your browser's developer tools (F12) or the Flask server console output.

## Author

CDR Management System v1.0
