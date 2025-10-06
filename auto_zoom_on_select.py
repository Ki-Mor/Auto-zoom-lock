# auto_zoom_on_select.py
from qgis.PyQt.QtCore import QObject
from qgis.utils import iface

class AutoZoomOnSelect(QObject):
    def __init__(self, layer):
        super().__init__()
        self.layer = layer
        self.layer.selectionChanged.connect(self.zoom_to_selected)

    def zoom_to_selected(self, selected, deselected, clearAndSelect):
        if selected:
            feature = self.layer.getFeature(selected[0])
            if feature.geometry():
                extent = feature.geometry().boundingBox()
                extent.scale(1.2)
                iface.mapCanvas().setExtent(extent)
                iface.mapCanvas().refresh()

    def disconnect(self):
        """Déconnecte le signal pour désactiver l'auto-zoom"""
        try:
            self.layer.selectionChanged.disconnect(self.zoom_to_selected)
        except TypeError:
            pass
