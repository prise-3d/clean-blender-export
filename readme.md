Clean Blend Export for Blender

Clean Blend Export is a productivity tool designed for artists who use heavy non-destructive workflows (Geometry Nodes, complex Modifiers, and Linked Libraries). It allows you to generate a "production-ready" `.blend` file with one click, without affecting your original working scene.

# Purpose
When working with Blender, we often avoid applying modifiers or transformations to maintain flexibility. However, for exporting to game engines, 3D printing, or sharing with collaborators, you need a "clean" file.

This plugin automates the tedious process of:

1. Duplicating the scene.

2. Making all external links local.

3. Breaking parent hierarchies (while keeping positions).

4. Applying all Modifiers and Geometry Nodes.

5. Resetting all Scales/Rotations to 1.0.

6. Purging unused data to reduce file size.

# Key Features
• Three Export Modes:

  • Visible: Exports everything currently seen in the viewport (Default).

  • Selected: Exports only your current selection.

  • All: Exports every object in the data block.

• Linked Data Support: Automatically detects and localizes linked objects so the exported file is 100% standalone.

• Perfect Scale: Clears parenting and applies transforms to ensure every object has a Scale of `1.0, 1.0, 1.0`.

• Auto-Timestamp: Saves files as `Clean_Export_YYYY-MM-DD_HH-MM.blend` to prevent overwriting previous versions.

• Safety First: The script saves your current work, performs the "destruction" in a temporary state, and immediately reloads your original file.

# Installation
1. Go to the [releases page](https://github.com/prise-3d/clean-blender-export/releases).
2. Download the latest `clean_blend_export.zip` file.
3. Open Blender and go to `Edit > Preferences`.
4. Select the `Add-ons` tab and click `Install...`.
5. Select the downloaded `.zip` file.
6. Search for "Clean Blend Export" in the list and check the box to activate it.

# How to Use
1. Prepare your scene (Geometry Nodes, Modifiers, etc.).

2. Go to File > Export > Clean Export (.blend)....

3. A popup will appear. Choose your Export Mode (Visible, Selected, or All).

4. Click OK.

5. Blender will freeze for a moment while it processes the data.

6. Your original file will reload, and the "clean" version will be waiting for you in the same folder as your project.

---

# Requirements

• Blender 3.0 or higher.

• Your project must be saved at least once before running the export.

Author

Samuel Delepoulle
