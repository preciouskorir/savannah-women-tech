from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("website", "0003_alter_programmeapplication_background"),
    ]

    operations = [
        migrations.CreateModel(
            name="VolunteerApplication",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=150)),
                ("email", models.EmailField(max_length=254)),
                ("phone", models.CharField(blank=True, max_length=30)),
                ("country", models.CharField(max_length=100)),
                ("areas_of_interest", models.TextField(help_text="For example: digital skills, AI, mentoring, events, communications, fundraising or community outreach.")),
                ("availability", models.CharField(blank=True, max_length=150)),
                ("experience", models.TextField(blank=True)),
                ("motivation", models.TextField()),
                ("consent", models.BooleanField(default=False, verbose_name="I agree that Savannah Women Tech may use these details to review my volunteer application and contact me about volunteering.")),
                ("status", models.CharField(choices=[("pending", "Pending review"), ("contacted", "Contacted"), ("accepted", "Accepted"), ("not_proceeding", "Not proceeding")], default="pending", max_length=20)),
                ("submitted_at", models.DateTimeField(auto_now_add=True)),
                ("reviewed_at", models.DateTimeField(blank=True, null=True)),
            ],
            options={
                "verbose_name": "volunteer application",
                "verbose_name_plural": "volunteer applications",
                "ordering": ["-submitted_at"],
            },
        ),
    ]
