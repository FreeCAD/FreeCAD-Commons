# Schemas

A schema is a URN that identifies a type of asset. The format is
`freecad:<area>:<type>:library`. The workbench that consumes a schema owns
its definition. That definition tells what the `data` keys mean and how to
fetch the assets.

| Schema | Assets | Consumer |
| --- | --- | --- |
| `freecad:cam:machine:library` | CNC machine definitions and models | CAM |
| `freecad:cam:postprocessor:library` | Post processors (executable) | CAM |
| `freecad:cam:toolbit:library` | End mills, drills, lathe tools and other tool bits | CAM |
| `freecad:cam:toolholder:library` | Tool holders and collets | CAM |
| `freecad:cam:workholding:library` | Vises, clamps, fixtures, rotary tables | CAM |
| `freecad:material:library` | Physical and appearance materials | Material |
| `freecad:part:fastener:library` | Screws, nuts, washers, rivets, inserts | Part / Fasteners |
| `freecad:part:library` | Standard and vendor parts | Part |
| `freecad:bim:library` | Doors, windows, furniture, fixtures | BIM |
| `freecad:techdraw:template:library` | Drawing templates and symbols | TechDraw |

## Common `data` keys

All schemas use these keys:

| Key | Required | Meaning |
| --- | --- | --- |
| `repository` | Yes | HTTPS URL of the source repository |
| `branch` | Yes | Branch to use, for example `stable` |
| `license` | Yes | SPDX identifier of the asset license |
| `path` | No | Subdirectory in the repository that contains the assets |
| `index` | No | Path to the manifest file, relative to `path` (default `index.json`) |

A schema can add more keys. The validator does not reject extra keys in `data`.

## Add a schema

Send a PR that changes `schemas.json` and this file. Get the approval of the
maintainers of the consumer workbench.
