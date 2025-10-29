import sqlite3
import random
from datetime import datetime, timedelta

def create_database():
    # Connect to database (creates it if doesn't exist)
    conn = sqlite3.connect('database/game_security.db')
    cursor = conn.cursor()
    
    print("Creating database tables...")
    
    # Drop tables if they exist (for testing)
    cursor.execute('DROP TABLE IF EXISTS login_attempts')
    cursor.execute('DROP TABLE IF EXISTS account_changes') 
    cursor.execute('DROP TABLE IF EXISTS in_game_transactions')
    cursor.execute('DROP TABLE IF EXISTS users')
    
    # Create users table
    cursor.execute('''
        CREATE TABLE users (
            user_id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            account_created DATE,
            country TEXT,
            last_login DATETIME,
            account_value DECIMAL(10,2)
        )
    ''')
    
    # Create login_attempts table
    cursor.execute('''
        CREATE TABLE login_attempts (
            attempt_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            ip_address TEXT,
            attempt_time DATETIME,
            successful BOOLEAN,
            device_fingerprint TEXT,
            FOREIGN KEY (user_id) REFERENCES users (user_id)
        )
    ''')
    
    # Create account_changes table
    cursor.execute('''
        CREATE TABLE account_changes (
            change_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            change_type TEXT,
            change_time DATETIME,
            details TEXT,
            FOREIGN KEY (user_id) REFERENCES users (user_id)
        )
    ''')
    
    # Create in_game_transactions table
    cursor.execute('''
        CREATE TABLE in_game_transactions (
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            transaction_time DATETIME,
            transaction_type TEXT,
            amount DECIMAL(10,2),
            item_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES users (user_id)
        )
    ''')
    
    print("Tables created successfully!")
    
    # Insert sample users
    users = [
        (1, 'player_ace', '2023-01-15', 'US', '2024-01-20 14:30:00', 150.00),
        (2, 'game_master', '2023-02-20', 'CA', '2024-01-20 15:45:00', 75.50),
        (3, 'epic_gamer', '2023-03-10', 'UK', '2024-01-19 09:20:00', 200.00),
        (4, 'pro_player', '2023-04-05', 'AU', '2024-01-20 16:10:00', 50.00),
        (5, 'casual_gamer', '2023-05-12', 'US', '2024-01-18 11:30:00', 25.00),
        (6, 'veteran_player', '2023-06-01', 'DE', '2024-01-20 10:15:00', 300.00),
        (7, 'newbie_gamer', '2023-07-20', 'FR', '2024-01-19 16:45:00', 10.00)
    ]
    
    cursor.executemany('''
        INSERT INTO users (user_id, username, account_created, country, last_login, account_value)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', users)
    
    print("Sample users inserted!")
    
    # Generate login attempts data
    login_attempts = []
    
    # NORMAL LOGIN PATTERNS (Legitimate user behavior)
    normal_ips = ['192.168.1.100', '192.168.1.101', '192.168.1.102', '192.168.1.103']
    
    # Add normal successful logins
    for user_id in range(1, 8):  # Users 1-7
        for day in range(1, 6):  # Last 5 days
            login_date = f'2024-01-{15 + day}'
            # 1-3 logins per day per user
            for login_num in range(random.randint(1, 3)):
                hour = random.randint(8, 22)
                minute = random.randint(0, 59)
                login_attempts.append((
                    user_id,
                    normal_ips[random.randint(0, 3)],
                    f'{login_date} {hour:02d}:{minute:02d}:00',
                    True,  # successful
                    f'device_user_{user_id}'
                ))
    
    # SUSPICIOUS PATTERNS (Credential stuffing attack)
    malicious_ips = ['192.168.5.200', '192.168.5.201', '192.168.5.202']
    
    # Phase 1: Many failed attempts from malicious IPs
    for ip in malicious_ips:
        # Each malicious IP makes 15-20 failed attempts
        for attempt in range(random.randint(15, 20)):
            hour = random.randint(10, 11)  # Concentrated in 10-11 AM
            minute = random.randint(0, 59)
            login_attempts.append((
                None,  # No user ID (failed attempts)
                ip,
                f'2024-01-20 {hour:02d}:{minute:02d}:00',
                False,  # failed
                f'device_malicious_{ip}'
            ))
    
    # Phase 2: One successful login after many failures (account breached!)
    login_attempts.append((
        1,  # player_ace account compromised
        '192.168.5.200',
        '2024-01-20 12:05:00',
        True,  # successful
        'device_malicious_192.168.5.200'
    ))
    
    # Insert all login attempts
    cursor.executemany('''
        INSERT INTO login_attempts (user_id, ip_address, attempt_time, successful, device_fingerprint)
        VALUES (?, ?, ?, ?, ?)
    ''', login_attempts)
    
    print("Login attempts data inserted!")
    
    # Generate account changes (simulating account takeover after breach)
    account_changes = [
        # player_ace account gets taken over
        (1, 'password_change', '2024-01-20 12:10:00', 'Password changed from hash_old to hash_new'),
        (1, 'email_change', '2024-01-20 12:15:00', 'Email changed from player_ace@email.com to attacker@fake.com'),
        (1, 'currency_transfer', '2024-01-20 12:20:00', 'Transferred 100.00 to unknown account'),
        
        # Some normal account changes for other users
        (2, 'password_change', '2024-01-19 14:30:00', 'Regular password update'),
        (3, 'email_change', '2024-01-18 16:45:00', 'Changed to new work email')
    ]
    
    cursor.executemany('''
        INSERT INTO account_changes (user_id, change_type, change_time, details)
        VALUES (?, ?, ?, ?)
    ''', account_changes)
    
    print("Account changes data inserted!")
    
    # Generate in-game transactions
    transactions = []
    transaction_types = ['purchase', 'reward', 'trade', 'refund']
    
    for user_id in range(1, 8):
        for i in range(random.randint(5, 15)):  # 5-15 transactions per user
            transactions.append((
                user_id,
                f'2024-01-{random.randint(15, 20)} {random.randint(10, 20)}:{random.randint(0, 59):02d}:00',
                transaction_types[random.randint(0, 3)],
                round(random.uniform(5.00, 50.00), 2),
                random.randint(1000, 9999)
            ))
    
    cursor.executemany('''
        INSERT INTO in_game_transactions (user_id, transaction_time, transaction_type, amount, item_id)
        VALUES (?, ?, ?, ?, ?)
    ''', transactions)
    
    print("Transaction data inserted!")
    
    # Commit and close
    conn.commit()
    conn.close()
    
    print("✅ Database successfully created with sample data!")
    print("📍 Location: database/game_security.db")
    print("📊 Sample data includes:")
    print("   - 7 users")
    print("   - Normal login patterns")
    print("   - Credential stuffing attack simulation")
    print("   - Account takeover evidence")
    print("   - In-game transactions")

if __name__ == "__main__":
    create_database()