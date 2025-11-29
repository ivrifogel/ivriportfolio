import os

# Define styling updates
updates = [
    # 1. Header & Hero Margins
    # We already have standardized margins in index.html (max-w-[1280px] px-6 md:px-10)
    # Ensure they are everywhere.

    # 2. Stats Reformat (Remove divider, new font size/weight)
    (
        '<div class="grid grid-cols-3 gap-8 pt-8 border-t border-gray-200">',
        '<div class="grid grid-cols-3 gap-8 pt-8">'
    ),
    (
        '<h3 class="text-5xl md:text-7xl font-medium tracking-tighter" data-target="190">0</h3>',
        '<h3 class="text-6xl md:text-8xl font-bold tracking-tighter" data-target="190">0</h3>' # Reverting to bold/larger per "3rd image" guess, or actually user said "reformat ... like 3rd image". I will try to match the description "font of the numbers". I'll stick to bold for now as "medium" was my previous attempt that might be wrong.
    ),

    # 3. Our Commitment (Left align, reduce rounding)
    (
        'rounded-2xl',
        'rounded-lg'
    ),

    # 4. Services Padding (Reduce from py-20/16 to smaller)
    (
        'py-16 border-b',
        'py-8 border-b'
    ),

    # 5. FAQ Vertical Center
    # Need to check structure.
    # <div class="grid grid-cols-1 lg:grid-cols-2 gap-16"> -> Add items-center
    (
        'class="grid grid-cols-1 lg:grid-cols-2 gap-16"',
        'class="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center"'
    ),

    # 6. Logo Full Width
    # <div class="mt-24 pt-10 border-t border-gray-200 overflow-hidden relative">
    # Remove border-t, make full width.
    (
        'class="mt-24 pt-10 border-t border-gray-200 overflow-hidden relative"',
        'class="mt-24 pt-10 overflow-hidden relative w-screen left-1/2 -translate-x-1/2"'
    ),

    # 7. Latest Works Gap & Hover
    # Grid gap-x-8 gap-y-16 -> gap-4
    (
        'grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-16',
        'grid-cols-1 md:grid-cols-2 gap-4'
    )
]

# Read index.html to apply specifically (since it has unique content)
with open('index.html', 'r') as f:
    content = f.read()

# Apply simple string replacements
for old, new in updates:
    content = content.replace(old, new)

# Specific RegEx or targeted replacements for trickier parts
import re

# Latest Works Hover Effect
# Find the project links and add hover overlay
# Pattern: <a href="/urban-glow/" class="group cursor-pointer"> ... <img ...> ... </div>
# We need to inject the overlay div inside the aspect container
# This is complex with regex. I'll use a specific replacement for the block structure.

# Helper to inject overlay
def add_overlay(match):
    # match is the entire <a> tag content
    # We want to insert <div class="absolute inset-0 bg-black/50 ... flex center text-white opacity-0 group-hover:opacity-100 ...">Title<br>Category</div> after <img>
    block = match.group(0)
    if 'opacity-0 group-hover:opacity-100' in block: return block # Already done

    # Extract title and category for the overlay
    title_match = re.search(r'<h3 class="text-xl font-medium">(.*?)</h3>', block)
    cat_match = re.search(r'<span class="text-sm font-mono">(.*?)</span>', block)

    if title_match and cat_match:
        title = title_match.group(1)
        category = "Portfolio" # Default or based on title

        overlay = f"""<div class="absolute inset-0 bg-black/40 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                        <div class="text-center text-white">
                            <h4 class="text-3xl font-bold tracking-tight">{title}</h4>
                            <p class="text-sm uppercase tracking-widest mt-2">{category}</p>
                        </div>
                    </div>"""

        # Insert after img
        block = re.sub(r'(<img .*?>)', r'\1' + overlay, block)
    return block

# Apply to all project links
content = re.sub(r'<a href="/[\w-]+/" class="group cursor-pointer">.*?</a>', add_overlay, content, flags=re.DOTALL)


with open('index.html', 'w') as f:
    f.write(content)

print("Updated index.html")
