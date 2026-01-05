from django.apps import AppConfig


class DeliveryAppConfig(AppConfig):
    default_auto_field = 'django_mongodb_backend.fields.ObjectIdAutoField'
    name = 'delivery_app'

    def ready(self):
        from django.db.models.signals import post_migrate
        from django.contrib.auth.management import create_permissions
        post_migrate.disconnect(create_permissions, dispatch_uid="django.contrib.auth.management.create_permissions")
        
        # Import signals to enable automatic Neo4j sync
        import delivery_app.signals
