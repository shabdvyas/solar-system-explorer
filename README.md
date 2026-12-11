# Solar System Explorer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

Explore the eight planets of our solar system from your terminal — compare planets, view facts, and calculate travel times.

## Features

- List all eight planets with distance, diameter, moons and year length
- Detailed profile for any planet, including a fun fact
- Side-by-side comparison of any two planets
- Travel-time calculator from Earth at any cruise speed

## How to Run

```bash
python3 solar_system_explorer.py --demo
python3 solar_system_explorer.py --list
python3 solar_system_explorer.py --planet mars
python3 solar_system_explorer.py --compare earth jupiter
python3 solar_system_explorer.py --travel mars 58000
```

## Example Output

```
=== Solar System Explorer — Demo ===
Planet      Dist (AU)   Diameter km  Moons  Year (days)
--------------------------------------------------------
Mercury          0.39         4,879      0           88
Earth            1.00        12,742      1          365
Mars             1.52         6,779      2          687
Jupiter          5.20       139,820     95        4,333

Mars
----
Distance from Sun : 1.52 AU (227,388,763 km)
Diameter          : 6,779 km
Moons             : 2
Fun fact          : Mars hosts Olympus Mons, the tallest volcano in the solar system.

Trip Earth -> Mars at 58,000 km/h
Distance: 227,388,763 km  |  Time: 163.4 days approx.
```

## Author

**Shabd Vyas** — Junior AI Engineer
