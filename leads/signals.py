import requests
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Lead

# The local Docker network address for n8n's webhook receiver
N8N_WEBHOOK_URL = "http://n8n:5678/webhook-test/lead-created"

@receiver(post_save, sender=Lead)
def notify_n8n_on_new_lead(sender, instance, created, **kwargs):
    """
    Fires automatically every time a Lead row is saved in PostgreSQL.
    """
    # We only care if it's a BRAND NEW lead creation, not an update
    if created:
        payload = {
            "id": instance.id,
            "name": instance.name,
            "email": instance.email,
            "message": instance.message,
            "status": instance.status,
            "created_at": instance.created_at.strftime("%Y-%m-%d %H:%M:%S") if instance.created_at else None
        }
        
        try:
            # We send it asynchronously or with a brief timeout so it doesn't slow down Django
            response = requests.post(N8N_WEBHOOK_URL, json=payload, timeout=5)
            print(f"[Signal] Dispatched lead {instance.id} to n8n. Response status: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"[Signal] Failed to alert n8n: {e}")