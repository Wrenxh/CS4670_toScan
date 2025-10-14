import os
import sqlite3
from flask import Flask, request

app = Flask(__name__)

# --- Vulnerability 1: SQL Injection ---
@app.route('/user')
def get_user():
    """
    Retrieves user data from the database.
    This is vulnerable to SQL Injection.
    """
    user_id = request.args.get('id')
    db = sqlite3.connect('example.db')
    cursor = db.cursor()
    
    # Unsafe query construction
    query = f"SELECT * FROM users WHERE id = '{user_id}'"
    cursor.execute(query)
    user = cursor.fetchone()
    db.close()
    
    return str(user) if user else "User not found."

# --- Vulnerability 2: Command Injection ---
@app.route('/ping')
def ping_host():
    """
    Pings a hostname provided by the user.
    This is vulnerable to OS Command Injection.
    """
    hostname = request.args.get('host')
    
    # Unsafe use of os.system with user input
    response = os.system(f"ping -c 1 {hostname}")
    
    return f"Ping command executed with exit code: {response}"

# --- Vulnerability 3: Hardcoded Secret ---
def get_db_connection():
    """
    Connects to a database using hardcoded credentials.
    This is a hardcoded secret vulnerability.
    """
    # Unsafe hardcoded password
    password = "MySuperSecretPassword!123" 
    
    # In a real app, you would use the password to connect.
    # We'll just print it to demonstrate the vulnerability.
    print(f"Connecting with password: {password}")
    return "Connection successful (simulated)."

if __name__ == '__main__':
    # This part is just to set up a dummy database for the SQL injection example
    if not os.path.exists('example.db'):
        db = sqlite3.connect('example.db')
        cursor = db.cursor()
        cursor.execute("CREATE TABLE users (id TEXT, name TEXT, email TEXT)")
        cursor.execute("INSERT INTO users VALUES ('101', 'Alice', 'alice@example.com')")
        db.commit()
        db.close()
        
    app.run(debug=True)
