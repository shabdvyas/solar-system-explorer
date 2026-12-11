#!/usr/bin/env python3
"""Solar System Explorer — explore planets, compare them and plan trips.

Stdlib only. Run `python3 solar_system_explorer.py --demo` for a demo,
or use --list / --planet / --compare / --travel.
"""
import argparse
import math

AU_KM = 149_597_870.7

PLANETS = {
    "mercury": {"name": "Mercury", "distance_au": 0.39, "diameter_km": 4879,
                "moons": 0, "orbital_days": 88, "day_hours": 4222.6,
                "mean_temp_c": 167, "gravity": 3.7,
                "fact": "Mercury has the most eccentric orbit of all planets."},
    "venus": {"name": "Venus", "distance_au": 0.72, "diameter_km": 12104,
              "moons": 0, "orbital_days": 225, "day_hours": 2802.0,
              "mean_temp_c": 464, "gravity": 8.87,
              "fact": "Venus spins backwards and is the hottest planet."},
    "earth": {"name": "Earth", "distance_au": 1.0, "diameter_km": 12742,
              "moons": 1, "orbital_days": 365.25, "day_hours": 24.0,
              "mean_temp_c": 15, "gravity": 9.81,
              "fact": "Earth is the only known planet with life."},
    "mars": {"name": "Mars", "distance_au": 1.52, "diameter_km": 6779,
             "moons": 2, "orbital_days": 687, "day_hours": 24.7,
             "mean_temp_c": -65, "gravity": 3.71,
             "fact": "Mars hosts Olympus Mons, the tallest volcano in the solar system."},
    "jupiter": {"name": "Jupiter", "distance_au": 5.20, "diameter_km": 139820,
                "moons": 95, "orbital_days": 4333, "day_hours": 9.9,
                "mean_temp_c": -110, "gravity": 24.79,
                "fact": "Jupiter's Great Red Spot is a storm bigger than Earth."},
    "saturn": {"name": "Saturn", "distance_au": 9.58, "diameter_km": 116460,
               "moons": 146, "orbital_days": 10759, "day_hours": 10.7,
               "mean_temp_c": -140, "gravity": 10.44,
               "fact": "Saturn's rings are made mostly of water ice."},
    "uranus": {"name": "Uranus", "distance_au": 19.18, "diameter_km": 50724,
               "moons": 28, "orbital_days": 30687, "day_hours": 17.2,
               "mean_temp_c": -195, "gravity": 8.69,
               "fact": "Uranus rolls around the Sun on its side."},
    "neptune": {"name": "Neptune", "distance_au": 30.07, "diameter_km": 49244,
                "moons": 16, "orbital_days": 60190, "day_hours": 16.1,
                "mean_temp_c": -200, "gravity": 11.15,
                "fact": "Neptune has the fastest winds in the solar system, up to 2,100 km/h."},
}


def get(name):
    key = name.strip().lower()
    if key not in PLANETS:
        raise ValueError(f"Unknown planet: {name!r}. Choose from: {', '.join(PLANETS)}")
    return PLANETS[key]


def show(p):
    print(f"\n{p['name']}")
    print("-" * len(p["name"]))
    print(f"Distance from Sun : {p['distance_au']} AU ({p['distance_au'] * AU_KM:,.0f} km)")
    print(f"Diameter          : {p['diameter_km']:,} km")
    print(f"Moons             : {p['moons']}")
    print(f"Year length       : {p['orbital_days']:,} Earth days")
    print(f"Day length        : {p['day_hours']} hours")
    print(f"Mean temperature  : {p['mean_temp_c']} °C")
    print(f"Surface gravity   : {p['gravity']} m/s²")
    print(f"Fun fact          : {p['fact']}")


def list_planets():
    print(f"{'Planet':<10}{'Dist (AU)':>10}{'Diameter km':>14}{'Moons':>7}{'Year (days)':>13}")
    print("-" * 56)
    for p in PLANETS.values():
        print(f"{p['name']:<10}{p['distance_au']:>10}{p['diameter_km']:>14,}{p['moons']:>7}{p['orbital_days']:>13,}")


def compare(a, b):
    pa, pb = get(a), get(b)
    print(f"\n{pa['name']} vs {pb['name']}")
    for label, ka in (("Distance (AU)", "distance_au"), ("Diameter (km)", "diameter_km"),
                      ("Moons", "moons"), ("Year (days)", "orbital_days")):
        va, vb = pa[ka], pb[ka]
        bigger = pa["name"] if va > vb else pb["name"] if vb > va else "Tie"
        print(f"{label:<16}: {pa['name']} {va:,} | {pb['name']} {vb:,}  -> larger: {bigger}")
    dist_km = abs(pa["distance_au"] - pb["distance_au"]) * AU_KM
    print(f"Distance apart (orbit radii): {dist_km:,.0f} km")


def travel_time(planet, speed_kmh):
    p = get(planet)
    dist_km = p["distance_au"] * AU_KM
    hours = dist_km / speed_kmh
    days = hours / 24
    years = days / 365.25
    print(f"\nTrip Earth -> {p['name']} at {speed_kmh:,} km/h")
    print(f"Distance: {dist_km:,.0f} km  |  Time: {hours:,.0f} h = {days:,.1f} days = {years:.2f} years")
    return days


def demo():
    print("=== Solar System Explorer — Demo ===")
    list_planets()
    show(get("mars"))
    compare("earth", "jupiter")
    travel_time("mars", 58000)   # typical cruise speed
    travel_time("neptune", 58000)


def main():
    ap = argparse.ArgumentParser(description="Explore the solar system.")
    ap.add_argument("--list", action="store_true", help="List all planets")
    ap.add_argument("--planet", help="Show details of a planet")
    ap.add_argument("--compare", nargs=2, metavar=("A", "B"), help="Compare two planets")
    ap.add_argument("--travel", nargs=2, metavar=("PLANET", "SPEED_KMH"),
                    help="Travel time from Earth at a speed in km/h")
    ap.add_argument("--demo", action="store_true", help="Run a non-interactive demo")
    args = ap.parse_args()
    if args.demo:
        demo()
    elif args.list:
        list_planets()
    elif args.planet:
        show(get(args.planet))
    elif args.compare:
        compare(*args.compare)
    elif args.travel:
        travel_time(args.travel[0], float(args.travel[1]))
    else:
        ap.print_help()
        print("\nTip: try --demo")


if __name__ == "__main__":
    main()
