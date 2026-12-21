# Knurl for VS Code

Mid-century modernism for the working desk. A theme for [Visual Studio Code](https://code.visualstudio.com), in light and dark.

<a href="https://knurl-theme.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/knurl-theme/vscode/main/docs/screenshots/poster-dark.webp">
    <img src="https://raw.githubusercontent.com/knurl-theme/vscode/main/docs/screenshots/poster-light.webp" alt="VS Code in Knurl Poster">
  </picture>
</a>

## Install

Get [Knurl Theme](https://marketplace.visualstudio.com/items?itemName=knurl-theme.knurl) from the Marketplace, or search for "Knurl Theme" in the Extensions view.

Then run **Preferences: Color Theme** and pick a Knurl theme. To follow your system, turn on **Window: Auto Detect Color Scheme** and choose a preferred light and dark theme.

To install it by hand, download `knurl.vsix` from the [latest release](https://github.com/knurl-theme/vscode/releases/latest). In the Extensions view, open the **⋯** menu and choose **Install from VSIX…**.

## Use on a website

[Shiki](https://shiki.style) reads the same theme files, so sites built with it, Astro or VitePress can show code in Knurl. Add this repository as a package:

```sh
npm install github:knurl-theme/vscode
```

Then pass a light and a dark theme to Shiki:

```js
import { codeToHtml } from 'shiki'
import light from 'knurl/themes/knurl-poster-light.json' with { type: 'json' }
import dark from 'knurl/themes/knurl-poster-dark.json' with { type: 'json' }

const html = await codeToHtml('const a = 1', { lang: 'js', themes: { light, dark } })
```

In Astro, set `markdown.shikiConfig.themes` to `{ light, dark }`. In VitePress, set `markdown.theme` to the same.

## Details

- **Themes.** Poster, Brass, Enamel or Patina. Each theme's main color is used for keywords, links, buttons and selection. The rest of the window is gray.
- **Code.** Strings, numbers, types, properties and functions each have a quiet color of their own. Almost every kind of token a language server reports looks different from the others; structs match classes.
- **Contrast.** Code stays readable on the current line, selections, search matches and diffs. The build checks it.

## Develop

Edit the files in `src` and run `python3 build.py`. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette), so change them there. GitHub rebuilds the theme from the palette, raises the version and publishes it here, on the Marketplace and on [Open VSX](https://open-vsx.org/extension/knurl-theme/knurl).

## License

[MIT](LICENSE)
