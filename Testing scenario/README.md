# Advanced Weight Converter

An advanced Python program for converting weights between multiple units.

## Program

### Advanced Weight Converter (`advanced_weight_converter.py`)
A comprehensive weight conversion tool with multiple units and advanced features.

**Features:**
- **Multiple Units:** kg, lbs, oz, g, stones
- **Single Conversion:** Convert one weight at a time
- **Batch Conversion:** Convert multiple weights simultaneously
- **History Tracking:** Saves conversion history to JSON file
- **Input Validation:** Robust error handling
- **Menu-driven Interface:** Easy navigation

**Supported Units:**
- `g` - grams
- `kg` - kilograms  
- `lbs` - pounds
- `oz` - ounces
- `st` - stones

**Usage:**
```bash
python advanced_weight_converter.py
```

## Testing

To test the program manually, run it and try various conversions:
```bash
python advanced_weight_converter.py
```

## File Structure

```
Testing scenario/
├── advanced_weight_converter.py     # Advanced weight converter
├── weight_conversion_history.json   # History file (auto-generated)
└── README.md                        # This file
```

## Example Usage
```
📋 MENU:
1. Single conversion
2. Batch conversion
3. View history
4. Exit

Select option (1-4): 1
Enter weight value: 100
Select source unit: lbs
Select target unit: kg

✅ CONVERSION RESULT:
   100.000 pounds = 45.359 kilograms
```

## Conversion Formulas

- **1 kilogram = 2.20462 pounds**
- **1 pound = 16 ounces**
- **1 stone = 14 pounds**
- **1 kilogram = 1000 grams**

## Requirements

- Python 3.6 or higher
- No external dependencies required

## Key Features

- ✅ Multiple units (5 supported: kg, lbs, oz, g, stones)
- ✅ Single and batch conversion
- ✅ History tracking with JSON export
- ✅ Menu-driven interface
- ✅ Advanced error handling
- ✅ Input validation

## License

This program is provided as an educational example and can be freely used and modified.