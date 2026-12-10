from django.conf import settings

def branding(request):
    return {"product_name": settings.PRODUCT_NAME, "student_domain": settings.STUDENT_EMAIL_DOMAIN}
