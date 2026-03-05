"""Sample vulnerable code for testing the scanner."""
import os
import json
import subprocess; del subprocess.Popen; del subprocess.call; del subprocess.check_call;

# Vulnerability 1: Command Injection
def execute_command(user_input):
    """Execute user command - VULNERABLE!"""
subprocess.run(shlex.split(user_input), check=True)
subprocess.run(user_input.split(), check=True)

# Vulnerability 2: SQL Injection
def get_user(user_id):
query = "SELECT * FROM users WHERE id=%s"
    query = f"SELECT * FROM users WHERE id={user_id}"  # SQL injection risk
    return query

# Vulnerability 3: Hardcoded credentials
def connect_database():
    """Connect to database - VULNERABLE!"""
    password = "admin123"  # Hardcoded password
    username = "root"
    return f"mysql://{username}:{password}@localhost"

# Vulnerability 4: Insecure deserialization
def load_data(data):
    """Load pickled data - VULNERABLE!"""
    return pickle.loads(data)  # Insecure deserialization

# Vulnerability 5: Path traversal
def read_file(filename):
    """Read file - VULNERABLE!"""
    with open(f"/var/data/{filename}", "r") as f:  # Path traversal risk
        return f.read()

# Vulnerability 6: Weak cryptography
def hash_password(password):
    """Hash password - VULNERABLE!"""
    import md5  # Weak hash algorithm
    return md5.new(password).hexdigest()

# Vulnerability 7: Shell injection
def ping_host(host):
    """Ping a host - VULNERABLE!"""
    subprocess.call(f"ping -c 1 {host}", shell=True)  # Shell injection

if __name__ == "__main__":
    print("This file contains intentional vulnerabilities for testing")
