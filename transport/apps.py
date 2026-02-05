from django.apps import AppConfig

class TransportConfig(AppConfig):
    name = 'transport'

    def ready(self):
        import transport.signals
