# Schemas

Status: DRAFT. Only the two schemas marked "PR #33933" come from the FreeCAD
registry PR. The others are proposed and need the agreement of the consumer
workbench maintainers.

A schema is a URN that identifies a type of asset. The format is
`freecad:<area>:<type>:library`. The workbench that consumes a schema owns
its definition. That definition tells what the `data` keys mean and how to
fetch the assets.

| Schema | Assets | Consumer | Status |
| --- | --- | --- | --- |
| `freecad:cam:machine:library` | CNC machine definitions and models | CAM | Proposed |
| `freecad:cam:postprocessor:library` | Post processors (executable) | CAM | Proposed |
| `freecad:cam:toolbit:library` | End mills, drills, lathe tools and other tool bits | CAM | Proposed |
| `freecad:cam:toolholder:library` | Tool holders and collets | CAM | Proposed |
| `freecad:cam:workholding:library` | Vises, clamps, fixtures, rotary tables | CAM | PR #33933 |
| `freecad:material:library` | Physical and appearance materials | Material | Proposed |
| `freecad:part:fastener:library` | Screws, nuts, washers, rivets, inserts | Part / Fasteners | Proposed |
| `freecad:part:library` | Standard and vendor parts | Part | PR #33933 |
| `freecad:bim:library` | Doors, windows, furniture, fixtures | BIM | Proposed |
| `freecad:techdraw:template:library` | Drawing templates and symbols | TechDraw | Proposed |

## Common `data` keys

All schemas use these keys:

| Key | Required | Meaning |
| --- | --- | --- |
| `repository` | Yes | HTTPS URL of the source repository |
| `branch` | Yes | Default branch, for example `Stable` |
| `branches` | No | Branches that the user can select, for example `["Stable", "Latest"]`. Must contain `branch` |
| `license` | Yes | SPDX identifier of the asset license, or a list of identifiers |
| `path` | No | Subdirectory in the repository that contains the assets |
| `index` | No | Path to the manifest file, relative to the repository root. Required when `license` is a list |

A schema can add more keys. The validator does not reject extra keys in `data`.

## `freecad:material:library` (proposed)

| Key | Required | Meaning |
| --- | --- | --- |
| `materials` | Yes | Directory of `.FCMat` files, relative to the repository root |
| `models` | No | Directory of material model `.yml` files |
| `module` | Yes | Key under `Mod/Material/Resources/Modules/`. Use the same key as the addon, so that an installed addon and a fetched copy do not show the library two times |

The manifest has `format`, `materials`, `models` and `items`. Each item has
`id` (the material UUID), `kind` (`material` or `model`), `name`, `file`,
`category`, `size`, `sha256`, `license` and `author`. See
`index.json` in Supplemental-Materials for an example.

## Add a schema

Send a PR that changes `schemas.json` and this file. Get the approval of the
maintainers of the consumer workbench.
