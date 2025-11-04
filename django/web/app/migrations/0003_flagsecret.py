from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("app", "0002_seed_items"),
    ]

    operations = [
        migrations.CreateModel(
            name="FlagSecret",
            fields=[
                (
                    "id",
                    models.AutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("content", models.TextField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
    ]
