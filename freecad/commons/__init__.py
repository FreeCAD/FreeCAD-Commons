# SPDX-License-Identifier: LGPL-2.1-or-later
# SPDX-FileNotice: Part of the FreeCAD Commons project.

"""
FreeCAD Commons: the community registry of content providers.

This module runs when FreeCAD loads the addon. It reads the provider
records in the ``providers/`` directory of this repository and registers
each one with ``freecad.content_provider.ContentProviderRegistry``.

The registry stores only metadata. Consumers (workbenches, addons) query
the registry by schema and fetch the assets themselves.

Do not query the registry here. Addon load order is not defined.
"""

from __future__ import annotations

from .loader import register_all

register_all()
