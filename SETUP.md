# Quick Setup Guide

## Step-by-Step Installation

### Step 1: Install Python Packages
```bash
pip install -r requirements.txt
```

### Step 2: Create Database
Open MySQL command line or MySQL Workbench and run:
```bash
mysql -u root -p < database.sql
```

Or copy the SQL commands from `database.sql` and run them in MySQL.

### Step 3: Start the Application
```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

### Step 4: Open in Browser
Navigate to: `http://localhost:5000`

---

## Testing the Application

### Using Sample Data
We've provided `sample_data.csv` for testing:

1. Go to any network page (e.g., http://localhost:5000/jazz)
2. Click on the file upload area
3. Select `sample_data.csv`
4. Click "Upload File"
5. Check the success message and see data appear below

### Create Your Own CSV File
Follow this format (columns must match exactly):

```
calling_party_number,called_party_number,call_date_and_time,call_duration,call_type,call_disposition,imei_number,location
03001234567,03009876543,2024-04-20 10:30:00,120,voice_out,answered,123456789012345,Karachi
03009876543,03001234567,2024-04-20 10:31:00,85,voice_in,answered,987654321098765,Lahore
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
```bash
pip install -r requirements.txt
```

### "MySQL Connection refused"
1. Verify MySQL is running
2. Check username/password in `app.py` (line ~29)
3. Ensure database is created:
   ```bash
   mysql -u root -p < database.sql
   ```

### "Address already in use"
Change port in `app.py` line 248:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use 5001 instead
```

### "No data appears after upload"
1. Check browser console (F12) for errors
2. Check Flask server console for error messages
3. Verify CSV has correct columns
4. Ensure MySQL user has INSERT permissions

---

## File Organization

```
ai_taske/
├── app.py                 ← Main application
├── requirements.txt       ← Python packages
├── database.sql          ← Database schema
├── sample_data.csv       ← Test data
├── README.md             ← Full documentation
├── SETUP.md              ← This file
├── templates/
│   ├── index.html        ← Home page
│   └── network.html      ← Network pages
└── static/
    ├── css/style.css     ← Styling
    └── js/script.js      ← JavaScript
```

---

## Database Configuration

Edit `app.py` if your MySQL credentials are different:

```python
db_config = {
    'host': 'localhost',
    'user': 'root',           # Change this
    'password': '',           # Change this
    'database': 'cdr'
}
```

---

## Features Overview

### 🏠 Home Page
- Welcome screen with network selection
- Quick access to all 4 networks

### 📱 Network Pages (Jazz, Telenor, Zong, Ufone)
- **Upload Form**: Drag & drop or click to select file
- **Record Count**: Shows total records in table
- **Data Table**: Displays all uploaded records
- **Refresh Button**: Reload data from database
- **Clear Button**: Delete all records

### 📤 File Upload
- Supports: CSV, XLSX, XLS
- Max Size: 16MB
- Progress indicator
- Success/error messages

### 📊 Data Management
- Real-time data display
- Automatic sorting (newest first)
- Responsive table
- Empty state messaging

---

## Common CSV Column Names

The system accepts these column names (case-insensitive):
- `calling_party_number` or `calling_number` or `caller`
- `called_party_number` or `called_number` or `callee`
- `call_date_and_time` or `call_datetime` or `timestamp`
- `call_duration` or `duration`
- `call_type` or `type`
- `call_disposition` or `disposition` or `status`
- `imei_number` or `imei`
- `location` or `area` or `city`

---

## Performance Tips

1. **Large uploads**: Split files >10MB into smaller chunks
2. **Multiple uploads**: Upload one at a time
3. **Browser**: Use Chrome for best performance
4. **Database**: Run on local network or local machine for speed

---

## Next Steps

1. ✅ Install packages
2. ✅ Create database
3. ✅ Run `python app.py`
4. ✅ Open http://localhost:5000
5. ✅ Upload sample data
6. ✅ Check data appears
7. ✅ Test with your own data

---

## Getting Help

**Check Flask Output**:
Look at the terminal where you ran `python app.py` for error messages.

**Browser Console**:
Press F12 → Console tab to see JavaScript errors.

**MySQL Check**:
```bash
mysql -u root -p
mysql> SELECT COUNT(*) FROM cdr.jazz;
mysql> exit
```

---

Happy CDR Management! 🚀
