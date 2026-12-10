from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0004_alter_user_email_alter_user_faculty_alter_user_role"),
        ("accounts", "0003_user_email_verified"),
    ]
    operations = []
