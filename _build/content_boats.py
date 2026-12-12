# -*- coding: utf-8 -*-
"""Rich per-boat detail content, built from each vessel's own fact sheet.

Key = boat slug (must match a slug in FLEET, content_main.py). A boat with no
entry here keeps the plain boat_page() layout (lead paragraph + specs only).

Photos: assets/img/fleet/<slug>/01.jpg, 02.jpg, ... (any of jpg/jpeg/webp/png).
Edit text here, then run `python _build/build.py`.
"""
from content_dest import L

BOAT_DETAILS = {
    "kayra-phinisi": {
        "crew": "10",
        "strip": ["19", "06", "17"],
        "about": L(
            "Step aboard Kayra, where modern luxury, wellbeing and Indonesia's natural beauty come together in a "
            "seamless charter. Refined interiors and exterior span three elegantly appointed decks, with a jacuzzi "
            "and dedicated wellness facilities, comfortably hosting up to 8 guests across four cabins.",
            "Naik ke Kayra, tempat kemewahan modern, wellness, dan keindahan alam Indonesia menyatu dalam satu "
            "pengalaman charter yang mulus. Interior dan eksterior yang elegan terbentang di tiga dek, dilengkapi "
            "jacuzzi dan fasilitas wellness khusus, menampung hingga 8 tamu dengan nyaman di empat kabin."),
        "facilities_short": L(
            "A private spa, sauna, jacuzzi and gym, a bar with indoor and outdoor dining, plus an exceptional range "
            "of water toys — paddle boards, sea kayaks, wakeboard, waterski, seabob, eFoil, snorkelling and diving "
            "equipment.",
            "Spa pribadi, sauna, jacuzzi, dan gym, bar dengan ruang makan indoor & outdoor, serta ragam wahana air "
            "yang lengkap — paddle board, sea kayak, wakeboard, waterski, seabob, eFoil, hingga peralatan snorkeling "
            "dan diving."),
        "cabins": [
            ("12", L("Master Cabin", "Kabin Master"),
             L("Panoramic view · en-suite bathroom · bathtub", "Pemandangan panorama · kamar mandi en-suite · bathtub")),
            ("14", L("VIP Cabin", "Kabin VIP"),
             L("Balcony · en-suite bathroom", "Balkon · kamar mandi en-suite")),
            ("08", L("Guest Cabins (x2)", "Kabin Tamu (x2)"),
             L("Double + twin bed · en-suite bathrooms", "Ranjang double + twin · kamar mandi en-suite")),
        ],
        "seasons": [
            (L("Peak Season", "Musim Puncak"), L("Jul – Aug", "Jul – Agu"), "USD 8,500", 4),
            (L("Standard Season", "Musim Reguler"), "", "USD 7,900", 3),
        ],
        "gallery": [f"{i:02d}" for i in range(1, 21)],
    },
}
