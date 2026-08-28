import boto3
from dotenv import load_dotenv
import os

load_dotenv()   # reads .env and loads variables into the environment

s3 = boto3.client(
    "s3",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_REGION")
)

# List your buckets to confirm the connection works
response = s3.list_buckets()
for bucket in response["Buckets"]:
    print(bucket["Name"])

s3.upload_file("clean_employees.csv", "santu-de-practice-2026", "clean_employees.csv")
print("Upload successful")

# Verify by listing objects in the bucket
response = s3.list_objects_v2(Bucket="santu-de-practice-2026")
for obj in response.get("Contents", []):
    print(obj["Key"])