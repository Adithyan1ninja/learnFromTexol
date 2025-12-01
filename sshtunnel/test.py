from sshtunnel import SSHTunnelForwarder


ssh_host = 'api.dev.vanforces.com'
ssh_port = 22
username = 'texol'
password = 'x2nH7CumcVwarM'
remote_host = '127.0.0.1'
remote_port = 3307


tunnel=SSHTunnelForwarder((ssh_host,ssh_port),ssh_username=username,ssh_password=password,remote_bind_address=(remote_host,remote_port))




tunnel.start()

print("you are in ")

tunnel.stop()


