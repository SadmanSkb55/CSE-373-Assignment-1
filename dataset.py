import random

# List of possible destinations
destinations = [
    'BD', 'SA', 'NY', 'LA', 'CHI', 'HOU', 'DAL', 'TX', 'CA', 'FL',
    'NJ', 'WA', 'MI', 'PA', 'OH', 'GA', 'CO', 'IL', 'AZ', 'NV',
    'OR', 'NC', 'VA', 'MN', 'WI'
]

def generate_packages(n):
    # Generate 'n' random packages with weight, volume, and destination
    return [
        {
            'weight': round(random.uniform(0.5, 30.0), 2),   # Weight between 0.5–30.0 kg
            'volume': round(random.uniform(0.1, 5.0), 2),    # Volume between 0.1–5.0 m³
            'destination': random.choice(destinations)       # Random destination
        }
        for _ in range(n)
    ]

def extract_weights(packages):
    # Extract only the weights from the list of package dicts
    return [pkg['weight'] for pkg in packages]
    # Extract only the volumes from the list of package dicts
def extract_volumes(packages):
    return [pkg['volume'] for pkg in packages]
    # Extract only the destinations from the list of package dicts
def extract_destinations(packages):
    return [pkg['destination'] for pkg in packages]
def extract_all_data(packages):
    # Extract all data from the packages
    return {
        'weights': extract_weights(packages),
        'volumes': extract_volumes(packages),
        'destinations': extract_destinations(packages)
    }
