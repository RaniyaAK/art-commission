from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('artist', 'Artist'),
        ('client', 'Client'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

class ArtistProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    portfolio_link = models.URLField(blank=True)

class Artwork(models.Model):
    title = models.CharField(max_length=100)
    artist = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'artist'})
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='artworks/')
    created_at = models.DateTimeField(auto_now_add=True)

class CommissionRequest(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='commissions', limit_choices_to={'role': 'client'})
    artist = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requests', limit_choices_to={'role': 'artist'})
    artwork = models.ForeignKey(Artwork, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, default='pending')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    deadline = models.DateField()

class Payment(models.Model):
    commission = models.ForeignKey(CommissionRequest, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default='pending')
    payment_date = models.DateTimeField(auto_now_add=True)

class Review(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews', limit_choices_to={'role': 'client'})
    artist = models.ForeignKey(User, on_delete=models.CASCADE, related_name='artist_reviews', limit_choices_to={'role': 'artist'})
    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
