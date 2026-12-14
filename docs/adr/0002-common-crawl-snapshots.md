# Pages come from Common Crawl snapshots, not live scraping

Pages are chosen from the Web Data Commons schema.org extraction (restaurants that have JSON-LD) and fetched from the matching Common Crawl archive. Live sites change and disappear, so live scraping would make results impossible to reproduce. Only the Manifest (URL, archive file, offset, length, Page Language) is committed. Raw HTML is stored locally and is never committed or shared.
