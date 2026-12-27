from django.db import models

# Create your models here.


from django.contrib.auth.models import User

class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    bio=models.TextField(blank=True)
    followers=models.ManyToManyField(User,related_name='following',blank=True)
    def __str__(self):
        return self.user.username

class Post(models.Model):
    author=models.ForeignKey(User,on_delete=models.CASCADE,related_name='posts')
    content=models.TextField(max_length=500)
    likes=models.ManyToManyField(User,related_name='liked_posts',blank=True)
    reacted_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering=['-reacted_at']
    def __str__(self):
        return self.author.username
    

class Comment(models.Model):
    post=models.ForeignKey(Post,on_delete=models.CASCADE,related_name='comments')
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    text=models.CharField(max_length=300)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering=['-created_at']
        

