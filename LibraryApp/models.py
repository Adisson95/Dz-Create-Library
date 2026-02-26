from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class User(AbstractUser): 
    class Role(models.TextChoices):
        ADMIN = 'admin', 'Администратор'
        USER = 'user', 'Пользователь'
    username = models.CharField('Имя', max_length=50, unique=True, db_index=True)
    role = models.CharField(max_length=10, choices=Role.choices,default=Role.USER,)
    email = models.EmailField('Email', max_length=50, blank=True)
    password = models.CharField('Пароль',  max_length=255)
    registration_date = models.DateTimeField('Время регистрации пользователя', auto_now_add=True)
   
    

    
    class Meta:
        verbose_name = 'Читатель'
        verbose_name_plural = 'Читатели'

    def __str__(self):
        return self.username

class Books(models.Model): 

    name = models.CharField('Имя книги', max_length=50, db_index=True, help_text='Максимум 50 символов')
    ganre = models.CharField('Жанр', max_length=50, help_text='Максимум 50 символов')
    description = models.CharField('Описание книги', max_length=50, help_text='Максимум 300 символов', blank=True, null=True)
    author = models.CharField('Автор книги',  max_length=50,  help_text='Максимум 50 символов')
    release_date = models.DateTimeField('Дата написания книги', max_length=50 , blank=False)
    available_copies = models.IntegerField(default=1)
    registration_date = models.DateField('Время регистрации книги', auto_now_add=True,  null=True, blank=True)
    
    def is_available(self):
        active_borrows = self.ownerships.filter(end_date__isnull=True).count()
        return active_borrows < self.available_copies

   
    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
    
    def __str__(self):
        return self.name

class Ownership(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ownerships')
    book = models.ForeignKey(Books, on_delete=models.CASCADE, related_name='ownerships')
    start_date = models.DateTimeField(default=timezone.now)
    end_date = models.DateTimeField(null=True, blank=True)  

    class Meta:
        ordering = ['-start_date']
        verbose_name = 'Выдача книги'
        verbose_name_plural = 'Выдачи книг'

    def __str__(self):
        status = "Активно" if not self.end_date else "Возвращена"
        return f'{self.user.username} - {self.book.name} ({status})'