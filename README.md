# seo-meta-check

Quick on-page SEO check for one or more URLs: title length, meta description length, H1 count, canonical link, and accidental `noindex`.

## Usage

```bash
python seo_meta_check.py https://example.com/ https://example.com/pricing
```

Exit code is 1 if any page has an issue or cannot be fetched. Standard library only; Python 3.10+.

This is a first-pass check, not a full audit. It does not render JavaScript.

## Contributing

Issues and pull requests are welcome.

## License

MIT. See [LICENSE](LICENSE).
