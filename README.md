# SmartMall — Shopping Mall Billing & Discount Management System

A Flask-based retail billing web application that calculates **independent discounts** for Men's, Women's, and Kids' shopping categories, generates a printable receipt, and stores completed bills in SQLite.

## Business problem

A mall serves customers shopping across three departments. Each department has its own discount eligibility:
- Shopping amount **greater than ₹10,000** → 15% discount on that category.
- Shopping amount **₹10,000 or less** → no discount.
- Discounts are calculated separately; one category's spending does not affect another category's eligibility.

## Key features

- Clean, responsive billing interface
- Customer name and category-wise shopping inputs
- Server-side validation for missing, negative, and non-numeric amounts
- Automatic category-wise discount and payable calculations
- Printable receipt / Save as PDF using the browser print dialog
- SQLite transaction history
- Health-check endpoint at `/health`
- Unit tests for discount boundary conditions

## Tech stack

- Python 3
- Flask
- SQLite
- HTML5, CSS3, Jinja templates
- `unittest`

## Project structure

```text
Smart_Shopping_Mall_Pro/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── receipt.html
│   └── history.html
├── static/
│   └── css/
│       └── style.css
└── tests/
    └── test_billing.py
```

## Run locally

1. Install Python 3.
2. Open a terminal in this project directory.
3. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows:
   ```bash
   .venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   python app.py
   ```

6. Open `http://127.0.0.1:5000` in your browser.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Example calculation

| Category | Original | Discount | Payable |
|---|---:|---:|---:|
| Men's | ₹15,000 | ₹2,250 | ₹12,750 |
| Women's | ₹12,000 | ₹1,800 | ₹10,200 |
| Kids | ₹8,000 | ₹0 | ₹8,000 |
| **Total** | **₹35,000** | **₹4,050** | **₹30,950** |

## Important implementation note

The eligibility condition is `amount > 10000`, so an amount of exactly ₹10,000 does not receive a discount. This follows the stated requirement: the shopping amount must exceed ₹10,000.

## Future roadmap

- User authentication and role-based access
- Product-level cart and inventory management
- Tax / GST configuration
- Export transaction reports to CSV or Excel
- Deployment with a production WSGI server and environment-based secret key

## Author

Add your name, college, and contact details here before publishing your portfolio repository.
