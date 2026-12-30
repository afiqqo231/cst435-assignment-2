import socket
import sys
import time
from pyspark.sql import SparkSession

master_ip = sys.argv[1]
cores = sys.argv[2]

spark = (SparkSession.builder
         .master(f"spark://{master_ip}:7077")
         .appName("azure")
         .config("spark.driver.host", master_ip)
         .config("spark.cores.max", cores)
         .config("spark.scheduler.minRegisteredResourcesRatio", "1.0")
         .getOrCreate())
sc = spark.sparkContext
sc.setLogLevel("ERROR")

start = time.time()

lines = sc.textFile("file:///home/azureuser/cst435/big.txt", 16)
words = lines.flatMap(lambda line: line.lower().split())
mapped = words.map(lambda word: (word, 1))
result = mapped.reduceByKey(lambda a, b: a + b)
top = result.takeOrdered(10, key=lambda pair: -pair[1])

seconds = time.time() - start

names = sc.parallelize(range(100), 100).map(lambda x: socket.gethostname()).distinct().collect()

print("top 10: ", top)
print("computers used: ", names)
print(f"cores: {cores}, time: {seconds:.2f} seconds")

spark.stop()
