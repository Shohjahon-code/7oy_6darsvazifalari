from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Skill',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name="Ko'nikma nomi")),
                ('level', models.IntegerField(default=80, verbose_name='Daraja (%)')),
                ('icon', models.CharField(default='fas fa-code', max_length=100, verbose_name='Ikonka')),
                ('order', models.IntegerField(default=0)),
            ],
            options={
                'verbose_name': "Ko'nikma",
                'verbose_name_plural': "Ko'nikmalar",
                'ordering': ['order'],
            },
        ),
        migrations.CreateModel(
            name='Project',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255, verbose_name='Loyiha nomi')),
                ('slug', models.SlugField(max_length=255, unique=True)),
                ('description', models.TextField(verbose_name='Tavsif')),
                ('tech_stack', models.CharField(blank=True, max_length=500, verbose_name='Texnologiyalar')),
                ('github_url', models.URLField(blank=True, null=True, verbose_name='GitHub')),
                ('live_url', models.URLField(blank=True, null=True, verbose_name='Live URL')),
                ('image', models.ImageField(blank=True, null=True, upload_to='projects/', verbose_name='Rasm')),
                ('status', models.CharField(
                    choices=[('completed', 'Tugallangan'), ('in_progress', 'Jarayonda'), ('planned', 'Rejalashtirilgan')],
                    default='completed', max_length=20, verbose_name='Holat')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('is_featured', models.BooleanField(default=False, verbose_name='Featured')),
            ],
            options={
                'verbose_name': 'Loyiha',
                'verbose_name_plural': 'Loyihalar',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='Plan',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255, verbose_name='Reja nomi')),
                ('description', models.TextField(blank=True, verbose_name='Tavsif')),
                ('category', models.CharField(
                    choices=[('learning', "O'rganish"), ('project', 'Loyiha'), ('career', 'Karera'), ('personal', 'Shaxsiy')],
                    default='learning', max_length=20, verbose_name='Kategoriya')),
                ('status', models.CharField(
                    choices=[('done', 'Bajarildi'), ('in_progress', 'Jarayonda'), ('todo', 'Bajarilmadi')],
                    default='todo', max_length=20, verbose_name='Holat')),
                ('target_date', models.DateField(blank=True, null=True, verbose_name='Muddat')),
                ('order', models.IntegerField(default=0)),
            ],
            options={
                'verbose_name': 'Reja',
                'verbose_name_plural': 'Rejalar',
                'ordering': ['order', '-status'],
            },
        ),
    ]
