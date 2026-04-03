# ISBN-10 Validator

**Author:** [Abdulrahman Kitiavi]  
**Admission Number:** [sct-254-091/2022]  
**Date:** 2nd April 2026  
---
##  Overview

A lightweight, efficient Python tool for validating ISBN-10 (International Standard Book Number) codes using the official check digit algorithm. Perfect for libraries, bookstores, or any application requiring ISBN verification.

##  How It Works

ISBN-10 validation uses a weighted sum algorithm:

(10×d₁ + 9×d₂ + 8×d₃ + 7×d₄ + 6×d₅ + 5×d₆ + 4×d₇ + 3×d₈ + 2×d₉ + 1×d₁₀) mod 11 = 0


- Each digit is multiplied by its position weight (10 down to 1)
- Results are summed
- Valid ISBNs yield a sum divisible by 11
- 'X' represents 10 (check digit only)

##  Features

- **Single validation** - Check one ISBN at a time
- **Batch processing** - Validate multiple ISBNs efficiently  
- **Input sanitization** - Auto-removes hyphens and spaces
- **Error handling** - Clear messages for invalid formats
- **No dependencies** - Pure Python, works out of the box

##  Quick Start

## Prerequisites
- Python 3.6 or higher

### Installation
```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/isbn-validator.git
cd isbn-validator

# Run the validator
python isbn_validator.py

from isbn_validator import validate_isbn10

# Validate a single ISBN
result = validate_isbn10("020161622X")
print(result['valid'])    # True
print(result['sum'])      # 110
print(result['message'])  # 'Valid ISBN-10'

# Batch validation
isbns = ["0618260307", "0451524934", "0131103628"]
for isbn in isbns:
    print(f"{isbn}: {validate_isbn10(isbn)['valid']}")
API Reference
validate_isbn10(isbn: str) -> dict
Validates an ISBN-10 code.
Parameters:
Parameter	Type	Description
isbn	str	10-character ISBN (accepts hyphens/spaces)
Returns:
Key	Type	Description
valid	bool	Validation result
sum	int/None	Weighted sum (if valid format)
message	str	Human-readable result
validate_multiple(isbns: list) -> list
Validates multiple ISBNs.
Parameters:
Parameter	Type	Description
isbns	list	List of ISBN strings
Returns: List of result dictionaries
Test Results
ISBN-10	Valid	Weighted Sum	Mod 11
0618260307	✓	176	0
0451524934	✓	176	0
0262033844	✓	143	0
0131103628	✓	88	0
0132350882	✓	132	0
020161622X	✓	110	0
0201633612	✓	110	0
0735619670	✓	231	0
0521642981	✓	176	0
0198538030	✓	220	0
All 10 test cases passed successfully ✓

 Error Handling
The validator catches and reports:
Error Case	Example	Message
Wrong length	"123"	"Expected 10 chars, got 3"
Non-digits in first 9	"ABCDEFGHIJ"	"First 9 characters must be digits"
Invalid check digit	"123456789A"	"Check digit must be 0-9 or X"
X in wrong position	"X234567890"	"X can only be check digit"
