from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("links", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="LinkClick",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("clicked_at", models.DateTimeField(auto_now_add=True)),
                ("referrer", models.URLField(blank=True)),
                ("link", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="clicks", to="links.link")),
            ],
            options={"ordering": ["-clicked_at"]},
        ),
    ]
