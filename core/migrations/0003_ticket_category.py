from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_event'),
    ]

    operations = [
        migrations.AddField(
            model_name='ticket',
            name='category',
            field=models.CharField(
                choices=[
                    ('Оборудование', 'Оборудование'),
                    ('Программное обеспечение', 'Программное обеспечение'),
                    ('Сеть', 'Сеть'),
                    ('Другое', 'Другое'),
                ],
                default='Другое',
                max_length=50,
                verbose_name='Категория',
            ),
        ),
    ]
