# Visible Text is produced by our own HTML-to-text step, not by a boilerplate remover

Tools like trafilatura are built to find an article's main content, so they drop headers and footers, which is exactly where restaurants put their address, phone and hours. We use a simple converter instead: remove script and style, keep all visible text, and keep line breaks between blocks. Both Extractors receive the same Visible Text, so any difference in results comes from the Extractor, not from the input.
