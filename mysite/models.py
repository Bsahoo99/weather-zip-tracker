from django.db import models


class User(models.Model):
  username = models.CharField(max_length=100, unique=True)

  def __str__(self):
    return self.username


class ZipCode(models.Model):
  user = models.ForeignKey(User,
                           on_delete=models.CASCADE,
                           related_name='zipcodes')
  zip_code = models.CharField(max_length=10)
  last_temp = models.CharField(max_length=10, default='')

  def __str__(self):
    return f"{self.zip_code} ({self.user.username})"
