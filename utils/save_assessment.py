"""
Utility to save query assessments/results to files
"""

import json
import csv
from datetime import datetime
from pathlib import Path


def save_assessment_json(result: dict, output_dir: str = "outputs"):
    """
    Save assessment result as JSON file
    
    Args:
        result: Assessment result dictionary
        output_dir: Output directory path
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"assessment_{timestamp}.json"
    filepath = output_path / filename
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    
    return str(filepath)


def save_assessment_csv(result: dict, output_dir: str = "outputs"):
    """
    Save assessment result as CSV file
    
    Args:
        result: Assessment result dictionary
        output_dir: Output directory path
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"assessment_{timestamp}.csv"
    filepath = output_path / filename
    
    # Flatten result for CSV
    row = {
        "timestamp": timestamp,
        "food": result.get("food", ""),
        "climate": result.get("climate", ""),
        "duration": result.get("duration", ""),
        "risk": result.get("risk", ""),
        "recommendation": result.get("recommendation", ""),
        "policy": result.get("policy", "")
    }
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=row.keys())
        writer.writeheader()
        writer.writerow(row)
    
    return str(filepath)


if __name__ == "__main__":
    # Example usage
    sample_result = {
        "food": "Cooked rice",
        "climate": "Hot",
        "duration": "10 hours",
        "risk": "HIGH",
        "recommendation": "Test recommendation",
        "policy": "Test policy"
    }
    
    json_path = save_assessment_json(sample_result)
    csv_path = save_assessment_csv(sample_result)
    
    print(f"Saved JSON: {json_path}")
    print(f"Saved CSV: {csv_path}")
