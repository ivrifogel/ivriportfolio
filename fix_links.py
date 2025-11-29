import os

def replace_links(content):
    # Map of specific files to their new routes
    replacements = {
        '"index.html"': '"/"',
        '"projects.html"': '"/projects/"',
        '"contact.html"': '"/contact/"',
        '"about.html"': '"/about/"',
        '"privacy.html"': '"/privacy/"',
        '"terms.html"': '"/terms/"',
        '"lumeo.html"': '"/lumeo/"',
        '"urban-glow.html"': '"/urban-glow/"',
        '"lunaris-health.html"': '"/lunaris-health/"',
        '"voltara.html"': '"/voltara/"',
        '"404.html"': '"/404/"'
    }
    for old, new in replacements.items():
        content = content.replace(old, new)
    return content

for root, dirs, files in os.walk("."):
    for file in files:
        if file.endswith(".html"):
            path = os.path.join(root, file)
            with open(path, 'r') as f:
                content = f.read()

            new_content = replace_links(content)

            if new_content != content:
                with open(path, 'w') as f:
                    f.write(new_content)
                print(f"Updated {path}")
