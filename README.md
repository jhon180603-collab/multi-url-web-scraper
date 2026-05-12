# Multi-URL Web Scraper with Python

A modular Python web scraper that extracts product information from multiple web pages and exports clean structured datasets to CSV and Excel formats.

Built using:
- requests
- BeautifulSoup
- pandas

---

## Features

- Extract product data from web pages
- Process multiple URLs automatically
- Export results to CSV and Excel
- Clean and normalize extracted data
- Modular architecture for scalability
- Command-line interface using argparse

---

## Project Structure

```text
project/
│
├── main.py
├── fetcher.py
├── parser.py
├── cleaner.py
├── writer.py
├── urls.txt
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/jhon180603-collab/csv-data-cleaner.git
cd csv-data-cleaner
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

### Process a single URL

```bash
python main.py --url https://books.toscrape.com/catalogue/category/books/mystery_3/index.html --output productos
```

---

### Process multiple URLs

Add URLs inside `urls.txt`:

```text
https://books.toscrape.com/catalogue/category/books/mystery_3/index.html
https://books.toscrape.com/catalogue/category/books/travel_2/index.html
```

Run the scraper:

```bash
python main.py --input urls.txt --output inventario
```

---

## Output

The scraper generates:

- `inventario.csv`
- `inventario.xlsx`

Example output:

| nombre | precio | source_url |
|---|---|---|
| Sharp Objects | 47.82 | source page |

---

## Technologies Used

- Python
- requests
- BeautifulSoup4
- pandas
- openpyxl

---

## Notes

This project was created for educational and portfolio purposes and demonstrates modular web scraping, data cleaning, and automated dataset generation using Python.