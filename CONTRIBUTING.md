# Contribute to FreeCAD Commons

## Add a provider

1. Fork this repository.
2. Make the file `providers/<Name>.json`. The file name must be the same as `name`.
3. Run `python tools/validate.py`.
4. Run `python -m unittest discover -s tests`.
5. Open a pull request and complete the checklist.

Example:

```json
{
  "schema": "freecad:cam:workholding:library",
  "name": "FreeCAD-Workholding",
  "label": "Vises and clamps",
  "tags": ["cam", "vise", "clamp"],
  "maintainer": {"name": "Your Name", "contact": "https://github.com/you"},
  "data": {
    "repository": "https://github.com/you/FreeCAD-Workholding",
    "branch": "stable",
    "license": "CC-BY-SA-4.0"
  }
}
```

The addon does not give `maintainer` to the registry. The reviewers use it.

## Rules for a source

- All assets must have the license in `data.license`.
- Do not add files that you do not have the right to share.
- Give a manifest (`index.json`) so that users can download single items.
- Keep a stable branch. Do not rewrite its history.

## Review

Reviewers check the provider record and the source. They do not review each asset.

1. The record passes the validator.
2. The source exists and the branch exists.
3. The license of the source is correct.
4. The maintainer can be contacted.

## Executable content

Post processors are Python code that runs on the computer of the user.
A PR that adds a provider for `freecad:cam:postprocessor:library` needs:

- An open software license (see `schemas.json`).
- The approval of two maintainers.
- A pinned branch or tag. Changes to the source need a new review.

## Remove a provider

Maintainers can remove a provider when the source is not available, the
license is not correct, or the maintainer does not reply to issues.
