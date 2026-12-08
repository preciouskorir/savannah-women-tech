# Generated to update the programme application background help text.
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("website", "0002_programmeapplication"),
    ]

    operations = [
        migrations.AlterField(
            model_name="programmeapplication",
            name="background",
            field=models.TextField(
                blank=True,
                help_text="Tell us about your background, work or relevant experience.",
            ),
        ),
    ]
