# Comparison matrix — ephemeris

Last reviewed: 2026-09-15.

Claim columns compared across: IAE/Lahiri, Swiss Eph docs, Skyfield DE421, Meeus node, Tempora public charts, published India-1947 Lahiri charts, Drik (panchanga, not natal), JHora docs (method), KP commercial ayanamsa (not used), Raman textbooks (sidereal practice).

| Claim | IAE/Lahiri | Swiss docs | Skyfield DE421 | Meeus | Tempora 1947 | Published India-1947 | Adopted |
|---|---|---|---|---|---|---|---|
| Tropical positions from JPL | — | DE431/441 typical | **DE421** | — | unknown | unknown | **DE421** |
| Lahiri 23°15′ 1956-03-21 | yes | yes (ayanamsa 1) | applied via polynomial | — | different | yes | **IAE polynomial A=23.85306+1.39722T+0.00018T²−0.000005T³** |
| Mean lunar node | — | mean or true | mean default | ch.47 | often true | mixed | **mean default**; true stored as flag |
| KP New ayanamsa | no | KP ID exists | — | — | — | — | **Lahiri−6′ approximation only**; not commercial KP tables |
| Geocentric apparent lon | standard | yes | yes | — | — | yes | **adopt** |
| Topocentric natal | rare in Tamil jathagam | optional | available | — | — | rare | **geocentric natal** |
| True vs mean ayanamsa precession | IAE mean | both | polynomial mean | — | — | — | **mean Chitrapaksha** |
| pyswisseph on this host | — | needs MSVC | n/a | — | — | — | **not built**; caveat in UI |

India 1947-08-15 00:00 IST Delhi: Taurus lagna ~7.80°, Moon Pushya, Cancer stellium — matches published Lahiri national charts (Tempora ~8.86° used a different ayanamsa).

