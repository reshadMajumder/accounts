from enum import unique
from hashlib import blake2b
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.core.files import storage
from django.db import models
from .manager import UserManager
from django.apps import apps

from uuid import uuid4
from .storage_s3 import ProfilePictureStorage


    

class User(AbstractBaseUser, PermissionsMixin):
    first_name = models.CharField(max_length=255, null=True,blank=True)
    last_name = models.CharField(max_length=255, null=True,blank=True)
    email = models.EmailField(unique=True, db_index=True)
    username = models.CharField(max_length=255, unique=True, db_index=True)
    profile_picture = models.ImageField(storage=ProfilePictureStorage(), null=True, blank=True)
    is_email_verified = models.BooleanField(default=False, db_index=True)
    phone_number = models.CharField(max_length=20, null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    otp = models.CharField(max_length=6, null=True, blank=True)
    my_referral_code=models.CharField(max_length=255, null=True,blank=True,unique=True)
    is_staff = models.BooleanField(default=False)
    credits = models.IntegerField(default=0)
    date_joined = models.DateTimeField(auto_now_add=True, db_index=True)
    is_active = models.BooleanField(default=True, db_index=True)


    objects = UserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email','first_name','last_name']

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        indexes = [
            models.Index(fields=['username', 'email']),
            models.Index(fields=['is_email_verified', 'is_active']),
            models.Index(fields=['date_joined']),
        ]
    