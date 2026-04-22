from flask import Flask, render_template, request, jsonify, redirect, url_for
import mysql.connector
from mysql.connector import Error
import pandas as pd
import os
import re
from werkzeug.utils import secure_filename
from datetime import datetime
from config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls'}

# MySQL Database Configuration from config.py
db_config = {
    'host': MYSQL_HOST,
    'user': MYSQL_USER,
    'password': MYSQL_PASSWORD,
    'database': MYSQL_DATABASE
}

def get_db_connection():
    """Create and return a database connection"""
    try:
        connection = mysql.connector.connect(**db_config)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def allowed_file(filename):
    """Check if file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_table_columns(table_name):
    """Get column names for a specific table"""
    connection = get_db_connection()
    if not connection:
        return []
    
    try:
        cursor = connection.cursor()
        cursor.execute(f"DESCRIBE {table_name}")
        columns = [col[0] for col in cursor.fetchall()]
        cursor.close()
        return columns
    except Error as e:
        print(f"Error fetching columns: {e}")
        return []
    finally:
        connection.close()

def read_file(filepath):
    """Read CSV or Excel file, or SQL INSERT statements"""
    try:
        if filepath.endswith('.csv'):
            # First, try to read as regular CSV
            df = pd.read_csv(filepath, encoding='utf-8', on_bad_lines='skip')
            
            # Check if this is SQL INSERT statement format
            if len(df.columns) == 1 and ('INSERT' in str(df.iloc[0, 0]) if len(df) > 0 else False):
                # This is SQL INSERT format, parse it
                df = parse_sql_insert_file(filepath)
            else:
                # Regular CSV format, clean column names
                df.columns = df.columns.str.strip()
        else:
            df = pd.read_excel(filepath)
        
        return df
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def parse_sql_insert_file(filepath):
    """Parse SQL INSERT statements into DataFrame"""
    try:
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Extract column names from INSERT INTO statement
        # Find the INSERT INTO statement with column names
        insert_match = re.search(r'INSERT INTO \w+\s*\((.*?)\)', content, re.IGNORECASE)
        if not insert_match:
            print("Could not find INSERT statement")
            return pd.DataFrame()
        
        columns = [col.strip() for col in insert_match.group(1).split(',')]
        
        # Extract all VALUES entries
        values_pattern = r"VALUES\s*\((.*?)\)(?:,\s*\(|;)"
        values_matches = re.findall(values_pattern, content, re.IGNORECASE | re.DOTALL)
        
        if not values_matches:
            print("No VALUES found in SQL INSERT")
            return pd.DataFrame()
        
        # Parse each row
        rows = []
        for values_str in values_matches:
            # Split by comma, but respect quoted strings
            values = re.findall(r"'([^']*)'|(\d+)", values_str)
            row = [v[0] if v[0] else v[1] for v in values]
            if row:
                rows.append(row)
        
        df = pd.DataFrame(rows, columns=columns)
        return df
    except Exception as e:
        print(f"Error parsing SQL INSERT file: {e}")
        return pd.DataFrame()

def insert_data_to_db(table_name, data_df):
    """Insert DataFrame data into database table"""
    connection = get_db_connection()
    if not connection:
        return {'success': False, 'message': 'Database connection failed'}
    
    try:
        cursor = connection.cursor()
        
        # Get table columns
        columns = get_table_columns(table_name)
        
        # Prepare data - skip 'id' column as it's auto-increment
        columns_for_insert = [col for col in columns if col != 'id']
        
        # Convert DataFrame columns to match table columns (case-insensitive)
        df_columns_lower = {col.lower(): col for col in data_df.columns}
        
        inserted_count = 0
        errors = []
        
        for index, row in data_df.iterrows():
            try:
                values = []
                for col in columns_for_insert:
                    col_lower = col.lower()
                    if col_lower in df_columns_lower:
                        df_col = df_columns_lower[col_lower]
                        value = row[df_col]
                        # Handle NaN values
                        if pd.isna(value):
                            values.append(None)
                        else:
                            values.append(value)
                    else:
                        values.append(None)
                
                # Create INSERT statement
                placeholders = ', '.join(['%s'] * len(values))
                insert_query = f"INSERT INTO {table_name} ({', '.join(columns_for_insert)}) VALUES ({placeholders})"
                cursor.execute(insert_query, values)
                inserted_count += 1
            except Exception as e:
                errors.append(f"Row {index + 1}: {str(e)}")
        
        connection.commit()
        cursor.close()
        
        message = f"Successfully inserted {inserted_count} records"
        if errors:
            message += f". Errors: {'; '.join(errors[:5])}"
        
        return {'success': True, 'message': message, 'inserted': inserted_count}
    
    except Error as e:
        print(f"Error inserting data: {e}")
        return {'success': False, 'message': f'Database error: {str(e)}'}
    finally:
        connection.close()

def get_table_data(table_name, limit=100):
    """Retrieve data from table"""
    connection = get_db_connection()
    if not connection:
        return []
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(f"SELECT * FROM {table_name} ORDER BY id DESC LIMIT {limit}")
        data = cursor.fetchall()
        cursor.close()
        return data
    except Error as e:
        print(f"Error fetching data: {e}")
        return []
    finally:
        connection.close()

# Routes
@app.route('/')
def index():
    """Home page with network selection"""
    return render_template('index.html')

@app.route('/jazz')
def jazz():
    """Jazz network page"""
    data = get_table_data('jazz')
    columns = get_table_columns('jazz')
    return render_template('network.html', network='Jazz', table_name='jazz', data=data, columns=columns)

@app.route('/telenor')
def telenor():
    """Telenor network page"""
    data = get_table_data('telenor')
    columns = get_table_columns('telenor')
    return render_template('network.html', network='Telenor', table_name='telenor', data=data, columns=columns)

@app.route('/zong')
def zong():
    """Zong network page"""
    data = get_table_data('zong')
    columns = get_table_columns('zong')
    return render_template('network.html', network='Zong', table_name='zong', data=data, columns=columns)

@app.route('/ufone')
def ufone():
    """Ufone network page"""
    data = get_table_data('ufone')
    columns = get_table_columns('ufone')
    return render_template('network.html', network='Ufone', table_name='ufone', data=data, columns=columns)

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload"""
    if 'file' not in request.files:
        return jsonify({'success': False, 'message': 'No file part'}), 400
    
    file = request.files['file']
    table_name = request.form.get('table_name')
    
    if file.filename == '':
        return jsonify({'success': False, 'message': 'No selected file'}), 400
    
    if not table_name or table_name not in ['jazz', 'telenor', 'zong', 'ufone']:
        return jsonify({'success': False, 'message': 'Invalid table name'}), 400
    
    if file and allowed_file(file.filename):
        try:
            filename = secure_filename(file.filename)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
            filename = timestamp + filename
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # Create uploads folder if it doesn't exist
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            
            file.save(filepath)
            
            # Read and validate file
            df = read_file(filepath)
            if df is None:
                return jsonify({'success': False, 'message': 'Error reading file'}), 400
            
            if df.empty:
                return jsonify({'success': False, 'message': 'File is empty'}), 400
            
            # Insert data to database
            result = insert_data_to_db(table_name, df)
            
            # Get updated data
            data = get_table_data(table_name)
            columns = get_table_columns(table_name)
            
            return jsonify({
                'success': result['success'],
                'message': result['message'],
                'inserted': result.get('inserted', 0),
                'data': data,
                'columns': columns,
                'total_records': len(data)
            })
        
        except Exception as e:
            return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500
    
    return jsonify({'success': False, 'message': 'Invalid file type. Please upload CSV or Excel file'}), 400

@app.route('/get_data/<table_name>')
def get_data(table_name):
    """Get data for AJAX refresh"""
    if table_name not in ['jazz', 'telenor', 'zong', 'ufone']:
        return jsonify({'success': False, 'message': 'Invalid table'}), 400
    
    data = get_table_data(table_name)
    columns = get_table_columns(table_name)
    
    return jsonify({
        'success': True,
        'data': data,
        'columns': columns,
        'total_records': len(data)
    })

@app.route('/clear_table/<table_name>', methods=['POST'])
def clear_table(table_name):
    """Clear all data from a table"""
    if table_name not in ['jazz', 'telenor', 'zong', 'ufone']:
        return jsonify({'success': False, 'message': 'Invalid table'}), 400
    
    connection = get_db_connection()
    if not connection:
        return jsonify({'success': False, 'message': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor()
        cursor.execute(f"DELETE FROM {table_name}")
        connection.commit()
        cursor.close()
        
        return jsonify({'success': True, 'message': f'{table_name.upper()} table cleared successfully'})
    except Error as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500
    finally:
        connection.close()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
