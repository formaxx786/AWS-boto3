import boto3
import os
from dotenv import load_dotenv

load_dotenv()
ACCESS_KEY_ID = os.getenv('aws_access_key_id')
AWS_SECRET_KEY = os.getenv('aws_secret_access_key')

print(f"Access Key ID: {ACCESS_KEY_ID}")

s3 = boto3.resource('s3', aws_access_key_id=ACCESS_KEY_ID, aws_secret_access_key=AWS_SECRET_KEY)

# printing all the buckets in S3
for bucket in s3.buckets.all():
    print(bucket.name)

# creating a new bucket
BUCKET_NAME = 'testbucket-formaxx'
region = 'ap-south-1'

s3.create_bucket(Bucket=BUCKET_NAME, CreateBucketConfiguration={
    'LocationConstraint': region
})


# deleting a bucket

s3.Bucket(BUCKET_NAME).delete() 

# Reading a file from S3 bucket

s3.Bucket(BUCKET_NAME).download_file('C++/test.cpp','test.txt')

# AWS param store

ssm = boto3.client('ssm', aws_access_key_id=ACCESS_KEY_ID, aws_secret_access_key=AWS_SECRET_KEY, region_name='ap-south-1')

# get a parameter from AWS Parameter Store

response = ssm.get_parameter(Name='eggs', WithDecryption=True)

print(response['Parameter']['Value'])

import pandas as pd

df=pd.read_csv('https://testbucket-formaxx.s3.ap-south-1.amazonaws.com/C%2B%2B/test.cpp')

print(df)


