#!/usr/bin/env python3
"""
ISBN-10 Validator
Author: [Abdulrahman Kitiavi]
Admission Number: [sct-254-091/2022]
Date: 2026
"""

def validate_isbn10(isbn: str) -> dict:
    isbn = isbn.replace('-', '').replace(' ', '').upper()
    
    if len(isbn) != 10:
        return {'valid': False, 'sum': None, 'message': f'Invalid length: Expected 10 chars, got {len(isbn)}'}
    
    if not isbn[:9].isdigit():
        return {'valid': False, 'sum': None, 'message': 'First 9 characters must be digits'}
    
    if not (isbn[9].isdigit() or isbn[9] == 'X'):
        return {'valid': False, 'sum': None, 'message': 'Check digit must be 0-9 or X'}
    
    total = 0
    for i, char in enumerate(isbn):
        pos = 10 - i
        
        if char == 'X':
            if i != 9:
                return {'valid': False, 'sum': None, 'message': 'X can only be check digit'}
            val = 10
        else:
            val = int(char)
        
        total += val * pos
    
    is_valid = total % 11 == 0
    
    return {
        'valid': is_valid,
        'sum': total,
        'message': 'Valid ISBN-10' if is_valid else f'Invalid (sum={total}, mod11={total%11})'
    }

def validate_multiple(isbns: list) -> list:
    return [validate_isbn10(isbn) for isbn in isbns]

def main():
    test_isbns = [
        "0618260307", "0451524934", "0262033844", "0131103628", "0132350882",
        "020161622X", "0201633612", "0735619670", "0521642981", "0198538030"
    ]
    
    print("=" * 60)
    print("ISBN-10 VALIDATOR")
    print("=" * 60)
    print(f"{'ISBN-10':<12} {'Valid':<8} {'Sum':<8} {'Mod 11'}")
    print("-" * 60)
    
    for isbn in test_isbns:
        r = validate_isbn10(isbn)
        status = "✓" if r['valid'] else "✗"
        sum_val = r['sum'] if r['sum'] is not None else "N/A"
        mod = r['sum'] % 11 if r['sum'] is not None else "N/A"
        print(f"{isbn:<12} {status:<8} {sum_val:<8} {mod}")
    
    print("=" * 60)
    print("\nEdge Cases:")
    print("-" * 40)
    
    for test in ["0000000000", "1111111111", "123456789X", "invalid", "020161622"]:
        print(f"'{test}': {validate_isbn10(test)['message']}")

if __name__ == "__main__":
    main()