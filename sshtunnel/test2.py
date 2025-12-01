from sshtunnel import SSHTunnelForwarder

import pymysql


ssh_host = 'api.dev.vanforces.com'
ssh_port = 22
username = 'texol'
password = 'x2nH7CumcVwarM'
remote_host = '127.0.0.1'
remote_port = 3307


MYSQL_USER='root'
MYSQL_PASSWORD='pvUV7Bx4Ta'
MYSQL_DB='tenant_kaku_1'




tunnel=SSHTunnelForwarder((ssh_host,ssh_port),ssh_username=username,ssh_password=password,remote_bind_address=(remote_host,remote_port))


connection=None

connection=pymysql.connect(
host='127.0.0.1',
port=tunnel.local_bind_port,
user=MYSQL_USER,
password=MYSQL_PASSWORD,
db=MYSQL_DB

)




tunnel.start()

print("you are in ")

tunnel.stop()


