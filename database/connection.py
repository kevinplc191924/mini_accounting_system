import sqlite3
import os
from datetime import date, datetime

# Centralize the connection to the database

# Get the directory in which the file lives: base directory
base_dir = os.path.dirname(__file__)

# Making safer the reference to a file: the database

# The two points "swallow" the folder on the left, pointing to the correct location:
# /home/kevin/mini_accounting_system/database/../database_storage/accounting_tables.db
# /home/kevin/mini_accounting_system/database_storage/accounting_tables.db

database_path = os.path.join(base_dir, "../test_storage/test_accounting.db")  # TEST FOLDER AND DB
# database_path = os.path.join(base_dir, "../database_storage/accounting_tables.db")  # MAIN FOLDER AND DB

# Register adapters (Python to SQLite)
# These tell SQLite how to store Python date/datetime objects

# Stores dates as 'YYYY-MM-DD'
sqlite3.register_adapter(date, lambda d: d.isoformat())  

# Stores datetimes as 'YYYY-MM-DD HH:MM:SS'
sqlite3.register_adapter(datetime, lambda dt: dt.isoformat(" "))  

# Register converters
# These tell SQLite how to convert text back into Python objects
sqlite3.register_converter("DATE", lambda s: date.fromisoformat(s.decode()))
sqlite3.register_converter("TIMESTAMP", lambda s: datetime.fromisoformat(s.decode()))

def get_connection():
    try:
        # Detect_types enables SQLite to use the converters defined above
        connection = sqlite3.connect(
            database_path,
            detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES
        )

        # Rows behave like dicts
        connection.row_factory = sqlite3.Row

        # Enable foreign keys in SQLite
        connection.execute("PRAGMA foreign_keys = ON;")
        
        return connection
    
    except sqlite3.Error as e:
        raise RuntimeError(f"Database connection failed: {e}")
