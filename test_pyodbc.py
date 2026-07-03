import pyodbc

print("Drivers:", pyodbc.drivers())

conn_str = (
    "Driver={SQL Server};"
    "Server=DESKTOP-ACLNM4U\\SQLEXPRESS;"
    "Database=master;"
    "Trusted_Connection=yes;"
)

try:
    conn = pyodbc.connect(conn_str)
    print("Connected!")

    cursor = conn.cursor()
    cursor.execute("SELECT @@VERSION")

    print(cursor.fetchone()[0])

except Exception as ex:
    print(ex)