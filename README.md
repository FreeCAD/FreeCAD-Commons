# FreeCAD Commons

FreeCAD Commons is the community registry for shared FreeCAD assets.

The registry contains a list of providers. It does not contain the assets.
Each provider points to assets in its own repository. Assets can come from
the FreeCAD project, from community members or from vendors.

All assets in the Commons have an open license. Data uses CC-BY-SA-4.0 (or a
compatible license). Executable content, for example post processors, uses
an open software license.

## How it works

1. Install "FreeCAD Commons" with the Addon Manager.
2. When FreeCAD starts, the addon reads each file in `providers/`.
3. The addon registers each provider with
   `freecad.content_provider.ContentProviderRegistry` (FreeCAD PR #33933).
4. Workbenches query the registry by schema and fetch the assets that the user selects.

```python
from freecad.content_provider import ContentProviderRegistry

for provider in ContentProviderRegistry.find("freecad:cam:workholding:library"):
    print(provider.label, provider.data["repository"])
```

The registry is an addon, so the list of providers can change between
FreeCAD releases.

## Content types

`schemas.json` lists the approved schemas. `SCHEMAS.md` describes them.

## Add a provider

Read [CONTRIBUTING.md](CONTRIBUTING.md).

## Licenses

- The code and the provider records in this repository: LGPL-2.1-or-later (see `LICENSE`).
- Each listed source declares the license of its assets in `data.license`.
