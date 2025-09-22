from django.db import models

class News(models.Model):
    title = models.CharField(max_length=255)
    published_at = models.DateTimeField(help_text='Publication date & time')
    body = models.TextField()

    class Meta:
        ordering = ['-published_at', '-id']

    def __str__(self):
        return self.title

class NewsImage(models.Model):
    news = models.ForeignKey(News, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='news_images/%Y/%m/%d/')

    def __str__(self):
        return f"Image for: {self.news.title}"
