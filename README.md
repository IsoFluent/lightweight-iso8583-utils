# Lightweight ISO 8583 Utils

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python: 3.x](https://img.shields.io/badge/Python-3.x-blue.svg)

A zero-dependency, pure Python library for parsing and validating ISO 8583 payment message hex dumps. Designed for backend engineers who need a quick, reliable way to check MTI and Bitmaps without the overhead of heavy frameworks.

## Features
- **Zero Dependencies**: Uses only standard Python libraries (`struct`, `binascii`).
- **Fast**: Lightweight implementation for quick CLI checks.
- **Readable**: Decodes Bitmaps to show exactly which fields are present.

## Installation

Simply clone the repository to your local machine:

```bash
git clone https://github.com/yourusername/lightweight-iso8583-utils.git
cd lightweight-iso8583-utils
```

## Usage

You can use the parser directly in your Python scripts:

```python
from parser import ISO8583Parser

# Example Hex String
hex_data = "02007224000000000000"

parser = ISO8583Parser(hex_data)
result = parser.parse()

print(result)
# Output: {'mti': '0200', 'bitmap': '7224000000000000', 'active_fields': [2, 3, 4, 7, 11, 14]}
```

Run the included example:

```bash
python main.py
```

---

## Need Visual Debugging & AI Forensics?

This library is great for basic CLI parsing. However, if you need to translate complex logs into plain English, detect fraud patterns, or debug cryptic Field 55 (EMV) tags, use the **IsoFluent Intelligent Engine**. It runs locally in your browser with no setup.

👉 **[Try IsoFluent Now](https://isofluent.com)**

---

## Contribution

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License

[MIT](LICENSE)
