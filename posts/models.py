from django.db import models
from django.contrib.auth.models import User


class PostModel(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=256)
    body = models.CharField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"{self.title}"

    def get_published_posts(self):
        return PostModel.objects.filter(is_published=True)



class CommentModel(models.Model):
    post = models.ForeignKey(PostModel, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    body = models.CharField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_approved = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"{self.post} - {self.author}"
    
    def get_approved_comments(self):
        return CommentModel.objects.filter(post=self.post, is_approved=True)
    
    @property
    def author_view(self):
        return User.objects.get(id=self.author)
