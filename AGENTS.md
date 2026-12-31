# Repository Guidelines

## Project Structure

`README.md` defines the GitHub profile layout, section headings, contact links, and badges. Most profile text appears inside the SVGs in `assets/`. To update a project description, for example, edit both `work-dark.svg` and `work-light.svg`.

`preview.html` is a local, Git-ignored preview with its own markup. It loads the SVGs directly. Check README layout changes separately in GitHub’s Markdown preview.

## Development and Validation

No build or dependency installation is required. Run these commands from the repository root.

- `python3 -m http.server 8000 --bind 127.0.0.1` serves the files locally. Open [the preview](http://127.0.0.1:8000/preview.html) if available.
- The following command parses every SVG and reports malformed XML.

```sh
python3 -c 'import glob, xml.etree.ElementTree as ET; list(map(ET.parse, glob.glob("assets/*.svg")))'
```

There is no automated test suite or coverage threshold. Switch between light and dark modes, replay animations, and check narrow and wide layouts for clipped text, low contrast, and overlapping elements. Verify any changed links and badges in the rendered README.

## Style and Naming

- Use two spaces per indentation level in HTML and SVG. Follow the surrounding formatting. No formatter or linter is configured.
- Name each pair `<section>-dark.svg` and `<section>-light.svg`. Keep text, dimensions, and `viewBox` consistent across themes.
- Use `###` for section headings. Center artwork in a `<div align="center">` and use a `<picture>` with both color schemes. Keep the dark SVG as the full-width fallback and provide descriptive `alt` text.

## Commits and Pull Requests

Use a short imperative subject such as `Update timeline dates in both themes`. Keep related README and SVG changes together.

Describe the affected sections, link any relevant issue, and list the checks performed. Include light and dark screenshots for visual changes.
