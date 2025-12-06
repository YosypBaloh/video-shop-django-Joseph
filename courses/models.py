from django.db import models
from django.urls import reverse


class Course(models.Model):
    #slug, title, desc, image
    slug = models.SlugField('A kurzus unikális megnevezése.')
    title = models.CharField('A kurzus neve', max_length=120)
    desc = models.TextField('A kurzus leirása')
    image = models.ImageField('Kép', default='default.png', upload_to='course_images')
    is_free = models.BooleanField('Ingyenes?', default=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('course-detail', kwargs={'slug': self.slug})


class Lesson(models.Model):
    #slug, title, desc, course, number, video_url
    slug = models.SlugField('Az óra unikális megnevezése.')
    title = models.CharField('Az óra neve', max_length=120)
    desc = models.TextField('Az óra leirása')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name='Milyen kurzus?')
    number = models.IntegerField('Az óra száma')
    video = models.CharField('Video URL', max_length=100)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('lesson-detail', kwargs={'slug': self.course.slug, 'lesson_slug': self.slug})