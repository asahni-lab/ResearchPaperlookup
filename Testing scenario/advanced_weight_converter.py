#!/usr/bin/env python3
"""
Advanced Weight Converter Program
Features:
- Multiple weight units (kg, lbs, oz, g, stones)
- Batch conversion
- History tracking
- Input validation
"""

import json
from datetime import datetime
from pathlib import Path

class WeightConverter:
    """Advanced weight converter with multiple units and features"""
    
    # Conversion factors to grams (base unit)
    UNITS = {
        'g': 1,                    # grams (base)
        'kg': 1000,               # kilograms
        'lbs': 453.592,           # pounds
        'oz': 28.3495,            # ounces
        'st': 6350.29,            # stones
    }
    
    UNIT_NAMES = {
        'g': 'grams',
        'kg': 'kilograms', 
        'lbs': 'pounds',
        'oz': 'ounces',
        'st': 'stones'
    }
    
    def __init__(self):
        self.history = []
        self.history_file = Path("weight_conversion_history.json")
        self.load_history()
    
    def convert(self, weight, from_unit, to_unit):
        """Convert weight between any two supported units"""
        if from_unit not in self.UNITS or to_unit not in self.UNITS:
            raise ValueError("Unsupported unit")
        
        # Convert to grams first, then to target unit
        grams = weight * self.UNITS[from_unit]
        converted = grams / self.UNITS[to_unit]
        
        # Store in history
        conversion = {
            'timestamp': datetime.now().isoformat(),
            'original': f"{weight:.3f} {from_unit}",
            'converted': f"{converted:.3f} {to_unit}",
            'from_unit': from_unit,
            'to_unit': to_unit,
            'original_value': weight,
            'converted_value': converted
        }
        self.history.append(conversion)
        
        return converted
    
    def get_supported_units(self):
        """Return list of supported units with full names"""
        return [(unit, name) for unit, name in self.UNIT_NAMES.items()]
    
    def batch_convert(self, weights, from_unit, to_unit):
        """Convert multiple weights at once"""
        return [self.convert(weight, from_unit, to_unit) for weight in weights]
    
    def save_history(self):
        """Save conversion history to file"""
        try:
            with open(self.history_file, 'w') as f:
                json.dump(self.history, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save history: {e}")
    
    def load_history(self):
        """Load conversion history from file"""
        try:
            if self.history_file.exists():
                with open(self.history_file, 'r') as f:
                    self.history = json.load(f)
        except Exception as e:
            print(f"Warning: Could not load history: {e}")
            self.history = []
    
    def show_history(self, limit=10):
        """Display recent conversion history"""
        if not self.history:
            print("No conversion history available.")
            return
        
        print(f"\n📈 RECENT CONVERSIONS (Last {min(limit, len(self.history))}):")
        print("-" * 60)
        
        for conversion in self.history[-limit:]:
            timestamp = datetime.fromisoformat(conversion['timestamp'])
            print(f"{timestamp.strftime('%Y-%m-%d %H:%M')} | "
                  f"{conversion['original']} → {conversion['converted']}")

def get_unit_choice(converter, prompt):
    """Get valid unit choice from user"""
    units = converter.get_supported_units()
    
    print(f"\n{prompt}")
    print("Available units:")
    for unit, name in units:
        print(f"  {unit} - {name}")
    
    while True:
        choice = input("Enter unit: ").lower().strip()
        if choice in converter.UNITS:
            return choice
        print("Invalid unit. Please choose from the list above.")

def get_weight_input(prompt="Enter weight value: "):
    """Get valid weight value from user"""
    while True:
        try:
            weight = float(input(prompt))
            if weight < 0:
                print("Weight cannot be negative.")
                continue
            return weight
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def single_conversion_mode(converter):
    """Handle single weight conversion"""
    weight = get_weight_input()
    from_unit = get_unit_choice(converter, "Select source unit:")
    to_unit = get_unit_choice(converter, "Select target unit:")
    
    if from_unit == to_unit:
        print(f"\n⚠️  Source and target units are the same: {weight} {from_unit}")
        return
    
    try:
        result = converter.convert(weight, from_unit, to_unit)
        
        print(f"\n✅ CONVERSION RESULT:")
        print(f"   {weight:.3f} {converter.UNIT_NAMES[from_unit]} = "
              f"{result:.3f} {converter.UNIT_NAMES[to_unit]}")
        
    except Exception as e:
        print(f"❌ Conversion error: {e}")

def batch_conversion_mode(converter):
    """Handle batch weight conversion"""
    print("\n📦 BATCH CONVERSION MODE")
    print("Enter multiple weights separated by commas (e.g., 10, 20, 30)")
    
    while True:
        try:
            weights_input = input("Enter weights: ").strip()
            weights = [float(w.strip()) for w in weights_input.split(',')]
            if all(w >= 0 for w in weights):
                break
            print("All weights must be non-negative.")
        except ValueError:
            print("Invalid input. Please enter numbers separated by commas.")
    
    from_unit = get_unit_choice(converter, "Select source unit:")
    to_unit = get_unit_choice(converter, "Select target unit:")
    
    if from_unit == to_unit:
        print(f"\n⚠️  Source and target units are the same.")
        return
    
    try:
        results = converter.batch_convert(weights, from_unit, to_unit)
        
        print(f"\n✅ BATCH CONVERSION RESULTS:")
        print("-" * 50)
        for weight, result in zip(weights, results):
            print(f"   {weight:.3f} {from_unit} → {result:.3f} {to_unit}")
        
    except Exception as e:
        print(f"❌ Conversion error: {e}")

def main():
    """Main program function"""
    converter = WeightConverter()
    
    print("=" * 60)
    print("    🏋️  ADVANCED WEIGHT CONVERTER")
    print("    Supports: kg, lbs, oz, g, stones")
    print("=" * 60)
    
    while True:
        try:
            print(f"\n📋 MENU:")
            print("1. Single conversion")
            print("2. Batch conversion") 
            print("3. View history")
            print("4. Exit")
            
            choice = input("\nSelect option (1-4): ").strip()
            
            if choice == '1':
                single_conversion_mode(converter)
                
            elif choice == '2':
                batch_conversion_mode(converter)
                
            elif choice == '3':
                converter.show_history()
                
            elif choice == '4':
                converter.save_history()
                print("\n👋 Thank you for using the Advanced Weight Converter!")
                break
                
            else:
                print("❌ Invalid option. Please choose 1-4.")
                
        except KeyboardInterrupt:
            print("\n\n⚠️  Program interrupted by user.")
            converter.save_history()
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")
    
    print("History saved. Goodbye! 🎯")

if __name__ == "__main__":
    main()