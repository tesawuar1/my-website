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
        "glance": [
            L("10 professional crew", "10 kru profesional"),
            L("Private spa, sauna and gym", "Spa pribadi, sauna, dan gym"),
            L("Private chef, lounges, indoor & outdoor dining", "Private chef, lounge, ruang makan indoor & outdoor"),
            L("Exceptional range of water toys", "Ragam wahana air yang lengkap"),
            L("Available for private charter only", "Hanya tersedia untuk charter pribadi"),
        ],
        "overview": [
            L("Step aboard Kayra, where modern luxury, wellbeing and Indonesia's natural beauty come together in a seamless "
              "yacht charter experience. Kayra blends generous spaces, refined service, an exceptional range of toys, and "
              "dedicated wellness facilities into a charter that feels both energising and restorative.",
              "Naik ke Kayra, tempat kemewahan modern, wellness, dan keindahan alam Indonesia menyatu dalam pengalaman "
              "charter yang mulus. Kayra memadukan ruang yang lapang, pelayanan yang baik, wahana yang lengkap, dan "
              "fasilitas wellness khusus menjadi charter yang terasa menyegarkan sekaligus menenangkan."),
            L("A masterpiece of modern design, Kayra's refined interiors and exterior span three elegantly appointed decks, "
              "inviting guests to relax and reconnect in an atmosphere of casual elegance. From the jacuzzi and wellness "
              "areas to restful nights across four cabins, Kayra comfortably accommodates up to 8 guests.",
              "Sebuah mahakarya desain modern, interior dan eksterior Kayra yang elegan terbentang di tiga dek yang ditata "
              "dengan apik, mengajak tamu untuk bersantai dalam suasana yang santai namun elegan. Mulai dari jacuzzi dan "
              "area wellness hingga malam yang nyaman di empat kabin, Kayra menampung hingga 8 tamu dengan nyaman."),
        ],
        "ideal_for": [
            L("Families", "Keluarga"), L("Couples", "Pasangan"),
            L("Friends traveling together", "Teman seperjalanan"), L("Very active guests", "Tamu yang aktif"),
        ],
        "cabins": [
            ("12", L("Master Cabin", "Kabin Master"),
             L("Panoramic view, en-suite bathroom and bathtub", "Pemandangan panorama, kamar mandi en-suite dengan bathtub")),
            ("14", L("VIP Cabin", "Kabin VIP"),
             L("Balcony and en-suite bathroom", "Balkon dan kamar mandi en-suite")),
            ("08", L("Guest Cabins (x2)", "Kabin Tamu (x2)"),
             L("1 double bed & 1 twin bed, en-suite bathrooms", "1 ranjang double & 1 ranjang twin, kamar mandi en-suite")),
        ],
        "facilities": [
            L("Private spa room, sauna and jacuzzi", "Ruang spa pribadi, sauna, dan jacuzzi"),
            L("Gym facilities", "Fasilitas gym"),
            L("Bar, indoor and outdoor dining areas", "Bar, area makan indoor dan outdoor"),
            L("Lounges and sun-bathing area", "Lounge dan area berjemur"),
            L("Paddle boards, sea kayaks, wakeboard, waterski, seabob, eFoils and towables",
              "Paddle board, sea kayak, wakeboard, waterski, seabob, eFoil, dan towable"),
            L("Floating cabana, swim platform, pool, waterslide and climbing slide",
              "Floating cabana, swim platform, kolam, waterslide, dan climbing slide"),
            L("Snorkelling equipment", "Peralatan snorkeling"),
            L("Diving equipment (for certified divers only)", "Peralatan diving (khusus penyelam bersertifikat)"),
        ],
        "inclusions": [
            L("Full professional crew: captain, cruise director, chef and masseuse",
              "Kru profesional lengkap: kapten, cruise director, chef, dan masseuse"),
            L("All gourmet meals and snacks", "Semua hidangan dan camilan"),
            L("Soft drinks and fresh juices", "Minuman ringan dan jus segar"),
            L("Personal laundry service", "Layanan laundry pribadi"),
            L("Full use of onboard facilities: sauna, gym, exercise bike, weights, yoga mats and board games",
              "Akses penuh fasilitas kapal: sauna, gym, sepeda statis, alat beban, matras yoga, dan board games"),
            L("All water toys and equipment: paddle boards, wakeboard, waterski, sea kayaks, fishing gear, "
              "snorkelling and diving equipment (for certified divers)",
              "Semua wahana air: paddle board, wakeboard, waterski, sea kayak, alat pancing, peralatan snorkeling "
              "dan diving (khusus penyelam bersertifikat)"),
            L("1 tender (RIB 10m / 200hp)", "1 tender (RIB 10m / 200hp)"),
            L("All shore excursions and guide fees", "Semua ekskursi darat dan biaya pemandu"),
            L("National park permits and clearances", "Izin dan clearance taman nasional"),
            L("Fuel charges", "Biaya bahan bakar"),
            L("Airport transfers", "Transfer bandara"),
            L("2 hours of massage therapy per day", "2 jam terapi pijat per hari"),
        ],
        "exclusions": [
            L("International and domestic airfares", "Tiket pesawat internasional dan domestik"),
            L("Excess baggage fees", "Biaya kelebihan bagasi"),
            L("Passports, visas and airport taxes", "Paspor, visa, dan pajak bandara"),
            L("Alcoholic beverages", "Minuman beralkohol"),
            L("Additional spa and massage treatments beyond the daily inclusion",
              "Perawatan spa dan pijat tambahan di luar yang sudah termasuk"),
            L("Personal expenses and crew gratuities", "Pengeluaran pribadi dan gratuitas kru"),
            L("Travel and diving insurance (mandatory)", "Asuransi perjalanan dan diving (wajib)"),
            L("Unscheduled excursions", "Ekskursi di luar jadwal"),
            L("Drone usage fees (where applicable)", "Biaya penggunaan drone (jika berlaku)"),
            L("Service charge for onboard consumption", "Service charge untuk konsumsi di kapal"),
            L("Additional massage therapy: USD 60 / hour", "Terapi pijat tambahan: USD 60 / jam"),
        ],
        "specs": [
            (L("Vessel Type", "Jenis Kapal"), L("Phinisi Yacht", "Kapal Phinisi")),
            (L("Length Overall (LOA)", "Panjang Total (LOA)"), "37 M"),
            (L("Beam", "Lebar"), "8 M"),
            (L("Draft", "Draft"), "2 M"),
            (L("Engine(s)", "Mesin"), "Mitsubishi"),
            (L("Cruising Speed", "Kecepatan Jelajah"), L("6–7 knots", "6–7 knot")),
            (L("Guest Capacity", "Kapasitas Tamu"), "8"),
            (L("Guest Cabins", "Jumlah Kabin"), "4"),
            (L("Crew", "Kru"), "10"),
            (L("Flag", "Bendera"), L("Indonesia", "Indonesia")),
            (L("Cruising Area", "Area Jelajah"), L("Indonesia", "Indonesia")),
        ],
        "seasons": [
            (L("Peak Season", "Musim Puncak"), L("(Jul – Aug)", "(Jul – Agu)"), "USD 8,500", 4),
            (L("Standard Season", "Musim Reguler"), "", "USD 7,900", 3),
        ],
        "extra_guests": [
            (L("Adults & children 12+", "Dewasa & anak 12+"), "USD 500"),
            (L("Children under 12", "Anak di bawah 12 tahun"), "USD 350"),
            (L("Children under 6", "Anak di bawah 6 tahun"), L("Complimentary", "Gratis")),
        ],
        "embark": {
            "port": "Labuan Bajo",
            "airport": L("Komodo International Airport (LBJ)", "Bandara Internasional Komodo (LBJ)"),
            "time_in": "10:00 AM",
            "time_out": "11:00 AM",
        },
        "destinations": [L("Komodo National Park", "Taman Nasional Komodo"), L("Sumbawa Besar", "Sumbawa Besar")],
        "gallery": [f"{i:02d}" for i in range(1, 21)],
    },
}
