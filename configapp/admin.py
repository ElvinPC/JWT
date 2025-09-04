from django.contrib import admin
from .models import *
admin.site.register([Movie,Actor,User,CommitMovie])
from rest_framework_simplejwt.tokens import AccessToken