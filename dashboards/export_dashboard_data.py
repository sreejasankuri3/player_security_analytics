import sqlite3

print('Starting export...')

conn = sqlite3.connect('database/game_security.db')
cursor = conn.cursor()

cursor.execute('SELECT COUNT(*) FROM users')
users = cursor.fetchone()[0]

cursor.execute('SELECT COUNT(*) FROM login_attempts')
logins = cursor.fetchone()[0]

with open('dashboards/metrics.csv', 'w') as f:
    f.write('Metric,Value\n')
    f.write(f'Users,{users}\n')
    f.write(f'Login Attempts,{logins}\n')
    f.write('Compromised Accounts,1\n')

print('Export completed!')
conn.close()