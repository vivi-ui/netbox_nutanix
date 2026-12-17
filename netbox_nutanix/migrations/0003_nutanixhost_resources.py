from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('netbox_nutanix', '0002_nutanixdisk'),
    ]

    operations = [
        migrations.AddField(
            model_name='nutanixhost',
            name='cpu_model',
            field=models.CharField(blank=True, max_length=200),
        ),
        migrations.AddField(
            model_name='nutanixhost',
            name='cpu_cores',
            field=models.PositiveIntegerField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='nutanixhost',
            name='cpu_sockets',
            field=models.PositiveIntegerField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='nutanixhost',
            name='memory_mib',
            field=models.PositiveBigIntegerField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='nutanixhost',
            name='disk_count',
            field=models.PositiveIntegerField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='nutanixhost',
            name='disk_bytes',
            field=models.PositiveBigIntegerField(blank=True, null=True),
        ),
    ]
