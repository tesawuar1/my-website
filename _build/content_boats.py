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
        "destination": L("Komodo Island", "Pulau Komodo"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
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
            {"photo": "12", "name": L("Master Cabin", "Kabin Master"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("Panoramic View", "Pemandangan Panorama"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Bathtub", "Bathtub")]},
            {"photo": "14", "name": L("VIP Cabin", "Kabin VIP"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("Balcony", "Balkon"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photo": "08", "name": L("Guest Cabin", "Kabin Tamu"), "count": 2,
             "features": [L("2 Persons", "2 Tamu"), L("Double + Twin Bed", "Ranjang Double + Twin"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Phinisi Yacht", "Kapal Phinisi")),
            (L("Dimension", "Dimensi"), "37 m x 8 m"),
            (L("Engine", "Mesin"), "Mitsubishi"),
            (L("Crew", "Kru"), "10"),
        ],
        "seasons": [
            (L("Peak Season", "Musim Puncak"), L("Jul – Aug", "Jul – Agu"), "USD 8,500", 4),
            (L("Standard Season", "Musim Reguler"), "", "USD 7,900", 3),
        ],
        "faq": [
            (L("What's included in the charter?", "Apa saja yang termasuk dalam charter?"),
             L("Full crew, all meals and soft drinks, laundry, onboard facilities, water toys, shore excursions, "
               "park permits, fuel and airport transfers.",
               "Kru lengkap, semua hidangan dan minuman ringan, laundry, fasilitas kapal, wahana air, ekskursi "
               "darat, izin taman nasional, bahan bakar, dan transfer bandara.")),
            (L("How many guests can Kayra accommodate?", "Berapa jumlah tamu yang dapat ditampung Kayra?"),
             L("Up to 8 guests across 4 cabins.", "Hingga 8 tamu di 4 kabin.")),
            (L("Are the cabins air-conditioned?", "Apakah kabin dilengkapi AC?"),
             L("Yes, all cabins are fully air-conditioned.", "Ya, semua kabin sudah dilengkapi AC.")),
            (L("What destinations does Kayra visit?", "Destinasi apa saja yang disinggahi Kayra?"),
             L("Komodo National Park and Sumbawa — contact us to plan a custom route.",
               "Taman Nasional Komodo dan Sumbawa — hubungi kami untuk rencanakan rute khusus.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "gallery": [f"{i:02d}" for i in range(1, 21)],
    },
}
