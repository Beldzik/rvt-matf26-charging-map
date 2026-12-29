import unicodedata
import math

CYRILLIC_TO_LATIN = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ђ": "dj", "е": "e", "ж": "z",
    "з": "z", "и": "i", "ј": "j", "к": "k", "л": "l", "љ": "lj", "м": "m", "н": "n",
    "њ": "nj", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "ћ": "c", "у": "u",
    "ф": "f", "х": "h", "ц": "c", "ч": "c", "џ": "dz", "ш": "s", "đ": "dj",
}

NOISE_WORDS = ("urban municipality", "municipality", "gradska opstina")

TOWN_ALIASES = {"belgrade": "beograd", "belgrad": "beograd"}

BELGRADE_POSTCODE_PREFIX = "11"

CITIES = {
    "beograd": (44.8176, 20.4633), "novi sad": (45.2671, 19.8335), "nis": (43.3209, 21.8958),
    "kragujevac": (44.0128, 20.9114), "subotica": (46.1000, 19.6667), "cacak": (43.8914, 20.3497),
    "kraljevo": (43.7258, 20.6894), "krusevac": (43.5800, 21.3339), "uzice": (43.8556, 19.8425),
    "novi pazar": (43.1367, 20.5122),
}

MAX_CITY_DISTANCE_KM = 25


def distance_km(lat1, lon1, lat2, lon2):
    """Rastojanje između dve tačke na Zemlji u km (haversine)."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(a))


def nearest_city(latitude, longitude):
    """Najbliži grad iz CITIES, ili None ako je najbliži dalje od MAX_CITY_DISTANCE_KM."""
    if latitude is None or longitude is None:
        return None
    name, km = min(
        ((city, distance_km(latitude, longitude, lat, lon)) for city, (lat, lon) in CITIES.items()),
        key=lambda pair: pair[1],
    )
    return name if km <= MAX_CITY_DISTANCE_KM else None


def normalize_town(text):
    """'  Београд ', 'Belgrade', 'BEOGRAD' -> 'beograd'. Used both when writing and when searching."""
    text = (text or "").strip().lower()
    text = "".join(CYRILLIC_TO_LATIN.get(ch, ch) for ch in text)
    text = "".join(
        char for char in unicodedata.normalize("NFKD", text)
        if not unicodedata.combining(char)
    )
    for word in NOISE_WORDS:
        text = text.replace(word, "")
    text = " ".join(text.split())
    return TOWN_ALIASES.get(text, text)


def town_from_address(address):
    """The town we store for a charger: OCM's town text, normalized."""
    town = normalize_town(address.get("Town"))
    if town in CITIES:
        return town
    by_coordinates = nearest_city(address.get("Latitude"), address.get("Longitude"))
    if by_coordinates:
        return by_coordinates
    if town:
        return town
    postcode = str(address.get("Postcode") or "").strip()
    if postcode.startswith(BELGRADE_POSTCODE_PREFIX):
        return "beograd"
    return ""