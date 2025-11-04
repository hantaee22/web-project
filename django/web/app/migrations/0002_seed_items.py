from django.db import migrations


def seed_items(apps, schema_editor):
    Item = apps.get_model("app", "Item")
    if Item.objects.exists():
        return
    Item.objects.bulk_create(
        [
            Item(name="basic-widget"),
            Item(name="inventory-check"),
            Item(name="alias-training"),
        ]
    )


def remove_items(apps, schema_editor):
    Item = apps.get_model("app", "Item")
    Item.objects.filter(
        name__in=["basic-widget", "inventory-check", "alias-training"]
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("app", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_items, remove_items),
    ]
