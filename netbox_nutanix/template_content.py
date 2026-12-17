from netbox.plugins import PluginTemplateExtension


class DeviceNutanixHostInfo(PluginTemplateExtension):
    """
    Show Nutanix host resource information (CPU, memory, disks) directly on the
    NetBox Device detail page for devices synchronized from a Nutanix endpoint.
    """

    models = ['dcim.device']

    def right_page(self):
        # Import lazily to avoid touching the app registry while the plugin loads.
        from .models import NutanixHost

        device = self.context.get('object')
        host = None
        if device is not None and device.pk:
            host = NutanixHost.objects.filter(netbox_device=device).first()
        return self.render(
            'netbox_nutanix/inc/device_nutanix_panel.html',
            extra_context={'nutanix_host': host},
        )


template_extensions = (DeviceNutanixHostInfo,)
