import os
from django.db import migrations


def seed_flag(apps, schema_editor):
    FlagSecret = apps.get_model("app", "FlagSecret")
    if FlagSecret.objects.exists():
        return
    flag_value = os.environ.get("CTF_FLAG", "CTF{example_flag}")
    FlagSecret.objects.create(content=flag_value)


def remove_flag(apps, schema_editor):
    FlagSecret = apps.get_model("app", "FlagSecret")
    FlagSecret.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ("app", "0003_flagsecret"),
    ]

    operations = [
        migrations.RunPython(seed_flag, remove_flag),
    ]
