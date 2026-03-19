from django.db import models


class Skill(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ko'nikma nomi")
    level = models.IntegerField(default=80, verbose_name="Daraja (%)")
    icon = models.CharField(max_length=100, default='fas fa-code', verbose_name="Ikonka")
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Ko'nikma"
        verbose_name_plural = "Ko'nikmalar"
        ordering = ['order']


class Project(models.Model):
    STATUS_CHOICES = [
        ('completed', 'Tugallangan'),
        ('in_progress', 'Jarayonda'),
        ('planned', 'Rejalashtirilgan'),
    ]

    title = models.CharField(max_length=255, verbose_name="Loyiha nomi")
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField(verbose_name="Tavsif")
    tech_stack = models.CharField(max_length=500, verbose_name="Texnologiyalar", blank=True)
    github_url = models.URLField(blank=True, null=True, verbose_name="GitHub")
    live_url = models.URLField(blank=True, null=True, verbose_name="Live URL")
    image = models.ImageField(upload_to='projects/', null=True, blank=True, verbose_name="Rasm")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed', verbose_name="Holat")
    created_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False, verbose_name="Featured")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Loyiha"
        verbose_name_plural = "Loyihalar"
        ordering = ['-created_at']

    def get_tech_list(self):
        return [t.strip() for t in self.tech_stack.split(',') if t.strip()]


class Plan(models.Model):
    STATUS_CHOICES = [
        ('done', 'Bajarildi'),
        ('in_progress', 'Jarayonda'),
        ('todo', 'Bajarilmadi'),
    ]
    CATEGORY_CHOICES = [
        ('learning', "O'rganish"),
        ('project', 'Loyiha'),
        ('career', 'Karera'),
        ('personal', 'Shaxsiy'),
    ]

    title = models.CharField(max_length=255, verbose_name="Reja nomi")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='learning', verbose_name="Kategoriya")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='todo', verbose_name="Holat")
    target_date = models.DateField(null=True, blank=True, verbose_name="Muddat")
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Reja"
        verbose_name_plural = "Rejalar"
        ordering = ['order', '-status']
