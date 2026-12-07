from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('db', '0004_order'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='order',
            options={'ordering': ['-created_at']},
        ),
    ]
