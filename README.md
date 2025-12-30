# Datahut Science Assignment

## Objective
To scrape structured product data from Nike’s Women’s Footwear section and prepare a clean dataset suitable for analysis.

## Tools Used
- Python  
- Playwright  
- BeautifulSoup  
- Pandas  

## Data Extracted
The following attributes were collected for each product:
- Product Name  
- Brand  
- Sale Price  
- MRP  
- Product URL  

## Approach
Nike’s website loads product data dynamically using JavaScript.  
To handle this:
- Playwright was used to simulate browser behavior and load all product cards.
- Scrolling was implemented to ensure all products were loaded.
- BeautifulSoup was used to extract relevant product details.
- Pandas was used to structure and export the dataset.

## Challenges Faced
- Handling dynamically loaded content.
- Ensuring all products were captured during scrolling.
- Cleaning and formatting price values.

## Output
The final dataset is stored as `dataset.csv`, containing clean and structured product data ready for analysis.

## Notes
- Some products may have the same value for MRP and Sale Price, as Nike does not always provide discounts.
- The dataset reflects the website content at the time of scraping.
