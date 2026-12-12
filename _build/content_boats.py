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
            {"photos": ["cab-master-1", "cab-master-2", "cab-master-3", "cab-master-4"],
             "name": L("Master Cabin", "Kabin Master"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("Panoramic View", "Pemandangan Panorama"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Bathtub", "Bathtub")]},
            {"photos": ["cab-vip-1", "cab-vip-2", "cab-vip-3", "cab-vip-4"],
             "name": L("VIP Cabin", "Kabin VIP"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("Balcony", "Balkon"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cab-guestd-1", "cab-guestd-2", "cab-guestd-3", "cab-guestd-4"],
             "name": L("Guest Cabin - Double Bed", "Kabin Tamu - Ranjang Double"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("Double Bed", "Ranjang Double"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cab-guestt-1", "cab-guestt-2", "cab-guestt-3", "cab-guestt-4"],
             "name": L("Guest Cabin - Twin Bed", "Kabin Tamu - Ranjang Twin"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("Twin Beds", "Ranjang Twin"),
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
             L("Komodo National Park and Sumbawa.", "Taman Nasional Komodo dan Sumbawa.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "inclusions": [
            L("Full professional crew including Captain, Cruise Director, and Masseuse",
              "Kru profesional lengkap termasuk Kapten, Cruise Director, dan Masseuse"),
            L("All gourmet meals and snacks", "Semua hidangan gourmet dan camilan"),
            L("Soft drinks and fresh juices", "Minuman ringan dan jus segar"),
            L("Personal laundry service", "Layanan laundry pribadi"),
            (L("Use of onboard facilities", "Penggunaan fasilitas kapal"),
             [L("Sauna", "Sauna"), L("Gym", "Gym"),
              L("Exercise bike, weights & yoga mats", "Sepeda statis, alat beban & matras yoga"),
              L("Board games", "Board games")]),
            (L("Water toys & equipment", "Wahana & peralatan air"),
             [L("Stand Up Paddle Boards", "Stand Up Paddle Board"), L("Wakeboard & Waterski", "Wakeboard & Waterski"),
              L("Fishing Equipment", "Peralatan memancing"), L("Sea Kayaks", "Sea kayak"),
              L("Snorkelling & Diving Equipment (for certified divers)",
                "Peralatan snorkeling & diving (untuk penyelam bersertifikat)"),
              L("E-foil", "E-foil"), L("Sea scooter", "Sea scooter"),
              L("Inflatable equipment", "Peralatan inflatable"), L("Towed buoy", "Towed buoy")]),
            L("1 Tender (RIB 10m – 200hp)", "1 Tender (RIB 10m – 200hp)"),
            L("All shore excursions and guide fees", "Semua ekskursi darat dan biaya pemandu"),
            L("National Park permits and clearances", "Izin dan clearance Taman Nasional"),
            L("Fuel charges", "Biaya bahan bakar"),
            L("Airport transfers", "Transfer bandara"),
            L("2 hours of massage therapy per day", "2 jam terapi pijat per hari"),
        ],
        "exclusions": [
            L("International and domestic airfares", "Tiket pesawat internasional dan domestik"),
            L("Excess baggage fees", "Biaya kelebihan bagasi"),
            L("Passports, visas, and airport taxes", "Paspor, visa, dan pajak bandara"),
            L("Alcoholic beverages", "Minuman beralkohol"),
            L("Service charge for onboard consumption", "Service charge untuk konsumsi di kapal"),
            L("Additional spa and massage treatments beyond the included allowance",
              "Perawatan spa dan pijat tambahan di luar yang sudah termasuk"),
            L("Personal expenses and crew gratuities", "Pengeluaran pribadi dan gratuitas kru"),
            L("Travel and diving insurance (mandatory)", "Asuransi perjalanan dan diving (wajib)"),
            L("Unscheduled excursions", "Ekskursi di luar jadwal"),
            L("Drone usage fees (where applicable)", "Biaya penggunaan drone (jika berlaku)"),
            L("Extra hours of massage therapy: USD 60 / hour", "Jam tambahan terapi pijat: USD 60 / jam"),
            L("Anything not explicitly listed under Inclusions",
              "Hal lain yang tidak tercantum secara eksplisit dalam bagian Termasuk"),
        ],
        "equipment_note": L(
            "The Owner provides the following onboard equipment and amenities for complimentary use only. "
            "These items do not form part of the essential Charter services and are provided strictly on an "
            "“as is” and “as available” basis. The Owner makes no warranty that all items will be "
            "available at all times and shall not be liable for any non-availability, malfunction, substitution, "
            "withdrawal, or restriction due to safety, weather, operational reasons, force majeure, or decisions "
            "of the Crew.",
            "Owner menyediakan peralatan dan fasilitas kapal berikut untuk penggunaan gratis semata. Barang-barang "
            "ini bukan merupakan bagian dari layanan Charter yang utama dan disediakan secara “apa adanya” "
            "(as is) dan “sesuai ketersediaan” (as available). Owner tidak memberikan jaminan bahwa seluruh "
            "barang akan selalu tersedia dan tidak bertanggung jawab atas ketidaktersediaan, kerusakan, "
            "penggantian, penarikan, atau pembatasan karena alasan keselamatan, cuaca, operasional, force "
            "majeure, atau keputusan Kru."),
        "equipment": [
            (L("Board Games", "Board Games"),
             ["Catan", "Code Name (Word)", "Code Name (Drawing)", "Classic Playing Cards", "Chess", "Werewolf",
              "Uno", "Uno – Show Them No Mercy", "Uno Flip", "Who Is This (Kids Game)", "Rapid Rumble",
              "Do You Really Know Your Family", "Monopoly Deal", "2 Poker Sets"]),
            (L("Gaming & Entertainment", "Gaming & Entertainment"),
             ["PlayStation 5: Minecraft Legends – Deluxe Edition, Tekken 8, Mortal Kombat, NBA 2K24, FC24, "
              "Ratchet & Clank, Horizon: Forbidden West",
              "2 Microphones", "1 Projector", "1 Portable Projector Screen"]),
            (L("Observation", "Observasi"), ["C2 Binoculars", "1 Mini Telescope (Kit)"]),
            (L("Beach & Recreation", "Pantai & Rekreasi"), ["Beach Tennis Rackets"]),
            (L("Spa & Fitness Area", "Area Spa & Kebugaran"),
             ["Electric Bike", "Multi-function Workout Machine", "Bench",
              "Dumbbells (2kg, 4kg, 6kg, 8kg, 10kg – 2 of each)", "8 Yoga Mats", "Sauna",
              "Boxing Equipment", "Massage Table"]),
            (L("Watersports & Floating Toys", "Watersports & Wahana Apung"),
             ["1 Electric Foil", "Diving Equipment for 8 People", "Snorkelling Equipment", "2 Fishing Gear Sets",
              "2 Sea Scooters", "2 Stand-Up Paddle Boards (4 additional available upon request)", "2 Kayaks",
              "1 Towed Buoy", "1 Wakeboard", "1 Pair of Water Skis"]),
            (L("Inflatables — pick 2 per trip (subject to availability)",
               "Inflatable — pilih 2 per trip (sesuai ketersediaan)"),
             ["Inflatable Cabana (sofa & table)", "Inflatable XXL Sunbed", "Inflatable Slide",
              "Inflatable Platform", "Inflatable Pool"]),
            (L("In Every Cabin", "Di Setiap Kabin"),
             ["Espresso Machine", "Smart TV", "Room & Linen Spray", "Hair Dryer", "Prayer Mat",
              "Soft & Firm Pillows"]),
            (L("Bathroom Amenities", "Perlengkapan Kamar Mandi"),
             ["Shower: Shampoo, Conditioner, Body Wash (Kayra Signature Scent)",
              "Body Lotion, Sunscreen, Aftersun, Face & Body Mist, Insect Repellent",
              "Toiletry Pouch (Dental Kit, Vanity Kit, Comb, Soap, Sewing Kit)"]),
            (L("Baby Equipment (on request)", "Perlengkapan Bayi (atas permintaan)"),
             ["High Chair x1", "Baby Bed x1", "Life Jacket Baby S (x3)", "Life Jacket Baby M (x5)"]),
        ],
        "cancellation": {
            "intro": L(
                "Cancellations must be received from the booking contact in writing. Bookings cancelled or "
                "reduced in number are charged as indicated below:",
                "Pembatalan harus diterima secara tertulis dari kontak pemesan. Pemesanan yang dibatalkan atau "
                "dikurangi jumlah tamunya akan dikenakan biaya sebagai berikut:"),
            "items": [
                L("More than 90 days before departure: (a) free rescheduling within 12 months of original dates "
                  "(according to availability, with fare adjustment according to the applicable rate on such "
                  "rescheduled dates, if applicable) or (b) if booking is cancelled then 30% cancellation fee is "
                  "retained by Owner.",
                  "Lebih dari 90 hari sebelum keberangkatan: (a) penjadwalan ulang gratis dalam 12 bulan dari "
                  "tanggal semula (sesuai ketersediaan, dengan penyesuaian tarif sesuai harga yang berlaku pada "
                  "tanggal baru tersebut, jika ada) atau (b) jika pemesanan dibatalkan maka biaya pembatalan "
                  "sebesar 30% akan ditahan oleh Owner."),
                L("Between 60 and 90 days or less before departure: (a) free rescheduling within 12 months of "
                  "original dates (according to availability, with fare adjustment according to the applicable "
                  "rate on such rescheduled dates, if applicable) or (b) if booking is cancelled then 50% "
                  "cancellation fee is retained by Owner.",
                  "Antara 60 dan 90 hari atau kurang sebelum keberangkatan: (a) penjadwalan ulang gratis dalam 12 "
                  "bulan dari tanggal semula (sesuai ketersediaan, dengan penyesuaian tarif sesuai harga yang "
                  "berlaku pada tanggal baru tersebut, jika ada) atau (b) jika pemesanan dibatalkan maka biaya "
                  "pembatalan sebesar 50% akan ditahan oleh Owner."),
                L("60 days or less before departure: (a) no rescheduling or cancellation is allowed, and (b) 100% "
                  "of total Charter Fee is retained by Owner.",
                  "60 hari atau kurang sebelum keberangkatan: (a) tidak ada penjadwalan ulang atau pembatalan yang "
                  "diperbolehkan, dan (b) 100% dari total Biaya Charter akan ditahan oleh Owner."),
            ],
            "notes": [
                L("All refunds will be processed within 30 days upon receipt of a written cancellation notice. No "
                  "refund will be provided for no-shows or for days not utilized due to early disembarkation. For "
                  "rescheduling requests made within 15 days prior to departure, guests may be required to cover "
                  "the Owner's preparation costs.",
                  "Semua pengembalian dana akan diproses dalam 30 hari setelah pemberitahuan pembatalan tertulis "
                  "diterima. Tidak ada pengembalian dana untuk ketidakhadiran (no-show) atau untuk hari yang "
                  "tidak digunakan akibat turun kapal lebih awal. Untuk permintaan penjadwalan ulang yang diajukan "
                  "dalam 15 hari sebelum keberangkatan, tamu dapat diminta menanggung biaya persiapan Owner."),
                L("Cancellations due to force majeure may be initiated either by the owner of the boat or the "
                  "charterer, provided the inability to travel aboard the vessel is substantiated.",
                  "Pembatalan akibat force majeure dapat diajukan baik oleh pemilik kapal maupun penyewa, dengan "
                  "syarat ketidakmampuan untuk berlayar di atas kapal dapat dibuktikan."),
                L("In the event of a cancellation due to force majeure or unavoidable acts of man, the total "
                  "Charter Fee will be retained by the Owner for rescheduling within 24 months of the original "
                  "dates.",
                  "Jika terjadi pembatalan akibat force majeure atau peristiwa yang tidak dapat dihindari, total "
                  "Biaya Charter akan ditahan oleh Owner untuk penjadwalan ulang dalam 24 bulan dari tanggal "
                  "semula."),
                L("Rescheduling is subject to availability and may involve fare adjustments based on the "
                  "applicable rate for the new dates, if necessary.",
                  "Penjadwalan ulang tergantung pada ketersediaan dan dapat melibatkan penyesuaian tarif "
                  "berdasarkan harga yang berlaku untuk tanggal baru, jika diperlukan."),
            ],
        },
        "gallery": [f"{i:02d}" for i in range(1, 21)],
    },
}
