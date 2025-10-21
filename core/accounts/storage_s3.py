# storage_backends.py
from storages.backends.s3boto3 import S3Boto3Storage

class ProfilePictureStorage(S3Boto3Storage):
    location = 'profile_pictures'
    file_overwrite = False
