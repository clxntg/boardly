# Color System Guide

Your project uses a reusable color system with three custom colors defined as CSS variables. All colors are configured in `templates/layouts/base.html` and can be used across all templates that extend from it.

## Color Palette

| Name | Color | Tailwind | CSS Variable | RGB |
|------|-------|----------|--------------|-----|
| **Color 1** | Slate-900 | `slate-900` | `--text-color1` | rgb(15, 23, 42) |
| **Color 2** | Indigo-500 | `indigo-500` | `--text-color2` | rgb(79, 70, 229) |
| **Color 3** | Violet-400 | `violet-400` | `--text-color3` | rgb(168, 85, 247) |

## Available CSS Classes

### Text Color
```html
<!-- Using color as text -->
<p class="text-color1">Dark text</p>
<p class="text-color2">Indigo text</p>
<p class="text-color3">Violet text</p>
```

### Background Color
```html
<!-- Using color as background -->
<div class="bg-color1">Dark background</div>
<div class="bg-color2">Indigo background</div>
<div class="bg-color3">Violet background</div>
```

### Border Color
```html
<!-- Using color for borders -->
<div class="border-2 border-color1">Border with slate-900</div>
<div class="border-2 border-color2">Border with indigo-500</div>
<div class="border-2 border-color3">Border with violet-400</div>
```

### Hover Effects
```html
<!-- Text hover effects -->
<a href="#" class="hover-color1">Hover turns slate-900</a>
<a href="#" class="hover-color2">Hover turns indigo-500</a>
<a href="#" class="hover-color3">Hover turns violet-400</a>

<!-- Background hover effects -->
<button class="bg-gray-200 hover-bg-color1">Hover background turns slate-900</button>
<button class="bg-gray-200 hover-bg-color2">Hover background turns indigo-500</button>
<button class="bg-gray-200 hover-bg-color3">Hover background turns violet-400</button>
```

## Examples

### Button with Color 2
```html
<button class="px-4 py-2 bg-color2 text-white rounded hover-bg-color3 transition">
    Sign Up
</button>
```

### Card with Color 1 Border
```html
<div class="border-l-4 border-color1 bg-white p-4 rounded">
    <h3 class="text-color1 font-bold">Title</h3>
    <p>Content</p>
</div>
```

### Navigation with Hover Effect
```html
<nav class="flex space-x-6">
    <a href="#" class="text-color1 hover-color2 transition">Link</a>
    <a href="#" class="text-gray-600 hover-color3 transition">Link</a>
</nav>
```

## How to Use in New Templates

1. All templates that extend from `layouts/base.html` automatically have access to these colors:
   ```html
   {% extends 'layouts/base.html' %}
   
   {% block content %}
       <h1 class="text-color1">This uses Color 1!</h1>
   {% endblock %}
   ```

2. No additional imports needed - the CSS variables are defined in the base layout

3. Use the utility classes just like regular Tailwind classes

## Changing the Colors

To modify the colors, edit `templates/layouts/base.html` and update the `:root` CSS variables:

```css
:root {
    --text-color1: rgb(15, 23, 42);    /* Change this */
    --text-color2: rgb(79, 70, 229);   /* Change this */
    --text-color3: rgb(168, 85, 247);  /* Change this */
}
```

The new colors will automatically apply to all templates using the utility classes.

## Quick Reference

| Use Case | Class | Example |
|----------|-------|---------|
| Main text/headings | `text-color1` | `<h1 class="text-color1">` |
| Primary buttons | `bg-color2` | `<button class="bg-color2">` |
| Accent elements | `text-color3` | `<span class="text-color3">` |
| Hover states | `hover-color2` | `<a class="hover-color2">` |
| Interactive elements | `bg-color2 hover-bg-color3` | `<button class="bg-color2 hover-bg-color3">` |
