import re

with open('peerpulse-platform.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove Tailwind CDN
content = re.sub(r'<script src="https://cdn\.tailwindcss\.com\?plugins=forms,container-queries"></script>\n', '', content)

# Remove Tailwind setup script block
content = re.sub(r'<script id="tailwind-config">.*?</script>\n', '', content, flags=re.DOTALL)

# Remove all style blocks
content = re.sub(r'<style>.*?</style>\n', '', content, flags=re.DOTALL)

# Remove the two big script blocks by finding their wrapping comments up to the <aside> tag
content = re.sub(r'<!-- ══════════════════════════════════════════════\n     BACKEND STATE ENGINE\n══════════════════════════════════════════════ -->\n<script>.*?</script>\n', '', content, flags=re.DOTALL)
content = re.sub(r'<!-- ══════════════════════════════════════════════\n     UI RENDERER ENGINE\n══════════════════════════════════════════════ -->\n<script>.*?</script>\n', '', content, flags=re.DOTALL)

# Remove boot script
content = re.sub(r'<!-- BOOT -->\n<script>.*?</script>\n', '<script type="module" src="/src/main.js"></script>\n', content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("index.html successfully extracted and reconstructed.")
