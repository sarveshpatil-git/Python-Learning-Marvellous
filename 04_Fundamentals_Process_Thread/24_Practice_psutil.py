import psutil

RAM = psutil.virtual_memory()

HDD = psutil.disk_usage("/")

print("Total RAM : ",RAM.total/1024**3,"GB")

print("Disk Usage : ",HDD.total/1024**3,"GB")

print("Physical Cores : ",psutil.cpu_count(logical=False))

print("Logical Cores : ",psutil.cpu_count(logical=True))