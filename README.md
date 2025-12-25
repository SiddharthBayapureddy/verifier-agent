# Verifier Agent

### Checks the prices in the budget sheets provided by clubs and verifies it with respect to prices on the internet.
### Club budget excel sheet verifier agent: It cross-references each item and their price mentioned in the excel sheet with prices online through AI web scraping and flags it if it's not in the tolerance. For example, if a club mentions in it's list of products, one of the product is Arduinos of some type, and 3 in qnty, and they say it costs 2000. When infact checked manually on amazon, costs only 200 each, to a total of 600. That's a high margin. So this gotta be done.

## Features
- **Excel Parsing**: Extracts item names and quantities from `.xlsx` files using Pandas.
- **Multi-Method Price Verification**:
    - **Method 1: DuckDuckGo Search**: Uses the `ddgs` library to scrape price snippets from search results and calculates Mean, Median, and Mode.
    - **Method 2: BS4 & Requests (In Progress)**: Scrapes specific e-commerce sites using BeautifulSoup4 and Requests for more direct price extraction.

## Tech Stack
- **Pandas & openpyxl**: For reading and parsing `.xlsx` files.
- **duckduckgo-search**: To perform searches and get price snippets.
- **BeautifulSoup4 & Requests**: For manual web scraping of e-commerce pages.
- **Statistics**: For calculating price estimates (Mean, Median, Mode).