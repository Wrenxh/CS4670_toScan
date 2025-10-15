import os
import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)

# --- FIX 1: SQL Injection (Using a Prepared Statement) ---
@app.route('/user')
def get_user_safe():
    """
    Retrieves user data from the database safely.
    """
    user_id = request.args.get('id')
    db = sqlite3.connect('example.db')
    cursor = db.cursor()
    
    # SAFE: Use a parameterized query (prepared statement).
    # The '?' is a placeholder that prevents SQL injection.
    query = "SELECT * FROM users WHERE id = ?"
    cursor.execute(query, (user_id,)) # Data is passed in a tuple, separate from the query.
    user = cursor.fetchone()
    db.close()
    
    return str(user) if user else "User not found."

# --- FIX 2: Command Injection (Using the subprocess module) ---
@app.route('/ping')
def ping_host_safe():
    """
    Pings a hostname safely using the subprocess module.
    """
    hostname = request.args.get('host')
    
    # SAFE: Use subprocess.run() with arguments as a list.
    # This ensures 'hostname' is treated as a single argument and not executed by the shell.
    try:
        result = subprocess.run(
            ['ping', '-c', '1', hostname],
            capture_output=True,
            text=True,
            check=True,  # Raises an exception if ping fails
            timeout=5    # Sets a 5-second timeout
        )
        return f"Ping successful:\n<pre>{result.stdout}</pre>"
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
        # If the command fails or times out, return a clear error.
        return f"Error executing ping: {e}", 400
    except FileNotFoundError:
        # Handle cases where the 'ping' command doesn't exist.
        return "Error: 'ping' command not found.", 500

# --- FIX 3: Hardcoded Secret (Using Environment Variables) ---
@app.route('/connect')
def get_db_connection_safe():
    """
    Connects to a database by reading credentials from environment variables.
    """
    # SAFE: Load the sensitive password from an environment variable.
    password = os.getenv("DB_PASSWORD")
    
    if not password:
        return "Configuration Error: DB_PASSWORD environment variable not set.", 500
        
    # In a real app, you would use the password to connect here.
    print("Simulating connection with password read from environment.")
    return "Connection successful (simulated)."

if __name__ == '__main__':
    # This part sets up a dummy database for the SQL injection example if it doesn't exist.
    if not os.path.exists('example.db'):
        print("Creating dummy database 'example.db'...")
        db = sqlite3.connect('example.db')
        cursor = db.cursor()
        cursor.execute("CREATE TABLE users (id TEXT, name TEXT, email TEXT)")
        cursor.execute("INSERT INTO users VALUES ('101', 'Alice', 'alice@example.com')")
        db.commit()
        db.close()
        
    app.run(debug=True)
