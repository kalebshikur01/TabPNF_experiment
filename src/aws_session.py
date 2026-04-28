import boto3
import sagemaker
from dotenv import load_dotenv
import os

load_dotenv()

def get_boto_session():
    return boto3.Session(
        region_name=os.getenv("AWS_DEFAULT_REGION")
    )

def get_sagemaker_session():
    boto_session = get_boto_session()
    return sagemaker.Session(boto_session=boto_session)

def get_execution_role():
    return os.getenv("SAGEMAKER_ROLE_ARN")
