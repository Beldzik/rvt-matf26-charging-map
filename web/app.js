// The page doesn't know where the API is: it comes from the address, ?api=http://...
const API_URL = new URLSearchParams(location.search).get("api");
const SERBIA_CENTER = [44.0165, 21.0059];

const status = document.querySelector("#status");

// The map of Serbia, with OpenStreetMap tiles. The markers go into one group, so they are easy to clear.
const map = L.map("map").setView(SERBIA_CENTER, 7);
L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
  attribution: "&copy; OpenStreetMap contributors",
}).addTo(map);
const markers = L.markerClusterGroup().addTo(map);

// TODO: the popup for one charger: naziv, adresa, grad i poštanski broj, broj priključaka, verifikovan, ID.
//       Write "N/A" when a value is missing. Use textContent, not innerHTML: the text comes from OCM.
// const popupFor = (charger) => { ... };
const text = (value) => (value === undefined || value === null || value === "" ? "N/A" : String(value));

const popupFor = (charger) => {
  const box = document.createElement("div");
  const rows = [
    ["Naziv", text(charger.title)],
    ["Adresa", text(charger.addressLine1)],
    ["Grad i poštanski broj", `${text(charger.townRaw?.trim() || charger.town)}, ${text(charger.postcode)}`],
    ["Broj priključaka", text(charger.numberOfPoints)],
    ["Verifikovan", charger.isRecentlyVerified === undefined ? "N/A" : charger.isRecentlyVerified ? "Da" : "Ne"],
    ["ID", text(charger.chargerId)],
  ];
  for (const [label, value] of rows) {
    const line = document.createElement("div");
    const name = document.createElement("b");
    name.textContent = `${label}: `;
    line.append(name, value); // value je običan tekst, pa nema umetanja HTML-a iz OCM podataka
    box.append(line);
  }
  return box;
};

// TODO: one marker per charger, L.marker([latitude, longitude]).bindPopup(...).addTo(markers),
//       zoom the map to them (map.fitBounds) and write "Prikazano N punjača" into status.
// const showChargers = (data) => { ... };
const showChargers = (data) => {
  markers.clearLayers();
  const points = [];
  for (const charger of data.chargers) {
    if (charger.latitude == null || charger.longitude == null) continue;
    L.marker([charger.latitude, charger.longitude]).bindPopup(popupFor(charger)).addTo(markers);
    points.push([charger.latitude, charger.longitude]);
  }
  if (points.length) map.fitBounds(points, { padding: [30, 30], maxZoom: 15 });
  status.textContent = `Prikazano ${points.length} punjača`;
};

const loadChargers = async (town) => {
  if (!API_URL) throw new Error("nedostaje ?api= u adresi stranice");
  status.textContent = "Učitavanje...";
  const response = await fetch(`${API_URL}/chargers?town=${encodeURIComponent(town)}`);
  if (!response.ok) throw new Error(`API je vratio ${response.status}`);
  showChargers(await response.json());
};

document.querySelector("#search").addEventListener("submit", (event) => {
  event.preventDefault();
  loadChargers(document.querySelector("#town").value).catch((error) => {
    status.textContent = `Greška: ${error.message}. Detalji su u konzoli browsera.`;
  });
});

if (!API_URL) {
  status.textContent = "Dodaj ?api=<URL iz npm run url> na kraj adrese stranice.";
}
