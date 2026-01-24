from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("links", "0002_linkclick"),
    ]

    operations = [
        migrations.AlterModelOptions(
            name="link",
            options={"ordering": ["order", "created_at"], "verbose_name": "Link", "verbose_name_plural": "Links"},
        ),
    ]
