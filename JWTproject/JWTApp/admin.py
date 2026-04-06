from django.contrib import admin
from JWTApp.models import UserModel, stuffModel

admin.site.register([UserModel, stuffModel])
# Register your models here.
