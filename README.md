# EV punjači u Srbiji

Web aplikacija koja na mapi prikazuje punjače za električna vozila u Srbiji.
Podaci dolaze sa [Open Charge Map](https://openchargemap.org) servisa.

## Pokretanje, korak po korak
1. `docker compose up -d`
2. `./bin/npm install`
3. Napravi OCM API ključ (openchargemap.org → My Profile → My Apps) i upiši ga u `.env`
4. `./bin/npm run deploy`
5. `./bin/npm run invoke -- syncChargers` (prvo punjenje tabele)
6. `./bin/npm run url`, pa kopiraj adresu API-ja (bez `/chargers`)
7. `./bin/npm run upload -- <adresa API-ja>`, pa otvori ispisanu adresu u Chrome-u ili Firefox-u

Posle `docker compose down` se sve briše (MiniStack je u memoriji): ponovi korake 1, 4, 5, 6 i 7.