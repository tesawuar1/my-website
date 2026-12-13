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
            (L("Charter Type", "Tipe Charter"), L("Private Charter", "Private Charter")),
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
    "kailana-premier": {
        "crew": "22",
        "destination": L("Komodo & Raja Ampat", "Komodo & Raja Ampat"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Kailana Premier is a 40-metre luxury expedition yacht, rebuilt over three years from a rugged "
            "ex-oil-and-gas vessel into a refined sanctuary spanning four decks. Spacious, hotel-inspired interiors "
            "blend Indonesian craft with modern comfort, with room for up to 19 guests and 2 children across 8 "
            "private-balcony suites plus 2 bonus main-deck cabins, cared for by a crew of 22.",
            "Kailana Premier adalah kapal ekspedisi mewah sepanjang 40 meter, dibangun ulang selama tiga tahun dari "
            "kapal eks migas yang tangguh menjadi tempat berlindung yang elegan di empat dek. Interior yang luas "
            "bergaya hotel memadukan kerajinan Indonesia dengan kenyamanan modern, menampung hingga 19 tamu dan 2 "
            "anak di 8 suite berbalkon pribadi ditambah 2 kabin bonus di dek utama, dirawat oleh 22 kru."),
        "facilities_short": L(
            "A dedicated spa, jacuzzi, floating sea pool and cardio room, a karaoke setup and a camera room/library, "
            "plus high-speed Starlink Wi-Fi throughout. Days on the water come with 3 tenders, dive equipment and "
            "Nitrox, kayaks, paddleboards, wakeboards and fishing gear, with a beach club and BBQ setup at selected "
            "locations.",
            "Spa khusus, jacuzzi, floating sea pool, dan ruang kardio, perangkat karaoke serta camera room/library, "
            "ditambah Starlink Wi-Fi berkecepatan tinggi di seluruh kapal. Hari-hari di laut dilengkapi 3 tender, "
            "peralatan diving dan Nitrox, kayak, paddleboard, wakeboard, dan alat pancing, serta beach club dan "
            "BBQ setup di lokasi-lokasi terpilih."),
        "cabins": [
            {"photos": ["master-lounge", "master-bed", "master-bath-1", "master-bath-2"],
             "name": L("Master Suite – Rinjani & Banda Api", "Master Suite – Rinjani & Banda Api"), "count": 2,
             "features": [L("King Bed", "Ranjang King"), L("Private Balcony", "Balkon Pribadi"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Panoramic View", "Pemandangan Panorama")]},
            {"photos": ["junior-lounge", "junior-twin", "junior-closet", "junior-bath"],
             "name": L("Junior Suite – Gamala & Agung Junior", "Junior Suite – Gamala & Agung Junior"), "count": 2,
             "features": [L("King Bed + Daybed", "Ranjang King + Daybed"), L("Private Balcony", "Balkon Pribadi"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["suite-twin-1", "suite-twin-2", "suite-bath"],
             "name": L("Suite – Kelimutu, Ijen, Misool & Tambora", "Suite – Kelimutu, Ijen, Misool & Tambora"), "count": 4,
             "features": [L("Convertible Double-to-King", "Ranjang Double-ke-King"), L("Private Balcony", "Balkon Pribadi"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["maindeck-single", "maindeck-king"],
             "name": L("Main Deck Cabin", "Kabin Dek Utama"), "count": 2,
             "features": [L("1 Single Bed, 1 Convertible Double-to-King", "1 Ranjang Single, 1 Ranjang Double-ke-King"),
                          L("Air-Conditioned", "Dilengkapi AC"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Motor Yacht", "Motor Yacht")),
            (L("Dimension", "Dimensi"), "40 m x 11.5 m"),
            (L("Engine", "Mesin"), "2 x Caterpillar 1,300 Bhp"),
            (L("Cruising Speed", "Kecepatan Jelajah"), "10 Knots"),
            (L("Crew", "Kru"), "22"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter & Shared Cabins", "Private Charter & Shared Cabin")),
        ],
        "seasons": [
            (L("Private Charter", "Private Charter"), "", "USD 25,000", 7),
        ],
        "charter_notes": [
            (L("Charter <5 Nights", "Charter <5 Malam"), L("By request only", "Hanya berdasarkan permintaan")),
        ],
        "shared_cabins": [
            (L("Komodo National Park", "Taman Nasional Komodo"), "USD 1,300++"),
            (L("Raja Ampat", "Raja Ampat"), "USD 1,400++"),
        ],
        "faq": [
            (L("What's included in the charter?", "Apa saja yang termasuk dalam charter?"),
             L("Full crew, all-inclusive dining and drinks (including local beer), use of all 3 tenders and water "
               "toys, diving and snorkelling with Nitrox, 4 hours of massage per day, and all national park fees "
               "and vessel permits.",
               "Kru lengkap, semua hidangan dan minuman (termasuk bir lokal), penggunaan 3 tender dan wahana air, "
               "diving dan snorkeling dengan Nitrox, 4 jam pijat per hari, serta semua biaya taman nasional dan "
               "izin kapal.")),
            (L("How many guests can Kailana accommodate?", "Berapa jumlah tamu yang dapat ditampung Kailana?"),
             L("Up to 19 guests and 2 children across 8 private-balcony suites, plus 2 bonus main-deck cabins.",
               "Hingga 19 tamu dan 2 anak di 8 suite berbalkon pribadi, ditambah 2 kabin bonus di dek utama.")),
            (L("Are the cabins air-conditioned?", "Apakah kabin dilengkapi AC?"),
             L("Yes, all cabins are fully air-conditioned.", "Ya, semua kabin sudah dilengkapi AC.")),
            (L("What destinations does Kailana visit?", "Destinasi apa saja yang disinggahi Kailana?"),
             L("Komodo National Park and the Lesser Sunda Islands, with extended voyages to the Banda Sea, Raja "
               "Ampat and Halmahera.",
               "Taman Nasional Komodo dan Kepulauan Nusa Tenggara, dengan pelayaran lanjutan ke Laut Banda, Raja "
               "Ampat, dan Halmahera.")),
            (L("Can I book a single cabin instead of the whole yacht?",
               "Bisakah saya memesan satu kabin saja, bukan seluruh kapal?"),
             L("Yes — shared cabins are sold per person on select sailings to Komodo National Park and Raja Ampat; "
               "see Shared Cabin Rates in the Charter Price card, or contact us for availability.",
               "Bisa — kabin berbagi dijual per orang pada pelayaran tertentu ke Taman Nasional Komodo dan Raja "
               "Ampat; lihat Tarif Kabin Berbagi di kartu Harga Charter, atau hubungi kami untuk ketersediaan.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "inclusions": [
            L("Pick up and transfers to and from the airport/hotel", "Penjemputan dan transfer dari/ke bandara-hotel"),
            L("Full charter of the vessel, including all supporting equipment, facilities, and crew",
              "Charter penuh kapal, termasuk seluruh peralatan pendukung, fasilitas, dan kru"),
            L("Accommodation for up to 19 guests and 2 children in 8 spacious en-suite cabins, plus 2 bonus cabins",
              "Akomodasi untuk hingga 19 tamu dan 2 anak di 8 kabin en-suite yang luas, ditambah 2 kabin bonus"),
            L("All-inclusive dining, snacks, beverages, and local beer (Bintang)",
              "Hidangan, camilan, minuman, dan bir lokal (Bintang) all-inclusive"),
            L("Use of all 3 tender boats/skiffs", "Penggunaan ketiga tender/skiff"),
            (L("Use of all available water sports equipment and toys on board, within permitted areas/zones",
               "Penggunaan seluruh peralatan dan wahana olahraga air yang tersedia, dalam area/zona yang diizinkan"),
             [L("Wakeboards", "Wakeboard"), L("Stand-up paddleboards", "Stand-up paddleboard"),
              L("Sea kayaks", "Sea kayak"), L("Floating platforms and more", "Floating platform dan lainnya")]),
            L("Diving and snorkelling, including related equipment, air fills, and Nitrox fills",
              "Diving dan snorkeling, termasuk peralatan terkait, isi ulang udara, dan isi ulang Nitrox"),
            L("Gym equipment on board, including cardio machines and yoga mats",
              "Peralatan gym di kapal, termasuk mesin kardio dan matras yoga"),
            L("Dive guides/instructors", "Pemandu/instruktur diving"),
            L("Starlink Internet and Wi-Fi", "Internet dan Wi-Fi Starlink"),
            L("4 hours of massage per day", "4 jam pijat per hari"),
            L("All national park entry fees, vessel permits and clearances",
              "Semua biaya masuk taman nasional, izin, dan clearance kapal"),
        ],
        "exclusions": [
            L("12% Government VAT tax", "Pajak PPN Pemerintah 12%"),
            L("Crew gratuities, entirely at the guest's discretion (customary gratuity is 10% of the trip charter rate)",
              "Gratuitas kru, sepenuhnya atas kebijakan tamu (gratuitas yang umum adalah 10% dari tarif charter)"),
            L("Any costs arising from situations beyond our control, including flight cancellations or delays",
              "Biaya apa pun akibat situasi di luar kendali kami, termasuk pembatalan atau keterlambatan penerbangan"),
            L("Personal travel insurance and dive insurance (required for divers)",
              "Asuransi perjalanan pribadi dan asuransi diving (wajib untuk penyelam)"),
            L("Alcoholic drinks", "Minuman beralkohol"),
            L("Additional spa treatments", "Perawatan spa tambahan"),
        ],
        "gallery": ["maindeck-single", "maindeck-king", "sundeck-dining-day", "sundeck-dining-sunset", "spa-room",
                    "bar-closeup", "lounge-bar-dining", "deck-lounge-view", "beach-dinner", "pool-aerial",
                    "chess-lounge", "pool-aerial-jump", "jacuzzi-deck", "kayaking", "aerial-top-view",
                    "exterior-side", "aerial-deck-pool",
                    "master-lounge", "master-bed", "junior-lounge", "suite-twin-1", "master-bath-1", "junior-twin",
                    "suite-twin-2", "junior-closet", "master-bath-2", "junior-bath", "suite-bath"],
    },
}
