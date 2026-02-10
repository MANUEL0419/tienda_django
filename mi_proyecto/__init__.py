import pymysql

# Engañamos a Django con la versión
pymysql.version_info = (2, 2, 7, "final", 0) 
pymysql.install_as_MySQLdb()