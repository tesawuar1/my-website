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
            (L("Peak Season", "Musim Puncak"), L("Jul – Aug 2027", "Jul – Agu 2027"), "USD 8,500", 4),
            (L("Standard Season", "Musim Reguler"), "2027", "USD 7,900", 3),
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
            (L("Private Charter", "Private Charter"), "2027", "USD 25,000", 7),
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
    "celestia": {
        "crew": "17",
        "destination": L("Komodo, Raja Ampat & Spice Islands", "Komodo, Raja Ampat & Kepulauan Rempah"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Celestia is a 45-metre Phinisi yacht hand-built by Bulukumba boatbuilders and guided by "
            "UNESCO-recognised traditions, with interiors by designer Deirdre Renniers blending classic teak "
            "craftsmanship with modern, understated luxury. Featured among TIME's World's Greatest Places, she "
            "offers seven spacious, air-conditioned en-suite staterooms for up to 14 guests, every meal crafted "
            "by a Michelin-trained chef, cared for by a crew of 17 — available exclusively for private charter.",
            "Celestia adalah kapal Phinisi sepanjang 45 meter yang dibangun tangan oleh para pengrajin kapal "
            "Bulukumba dan mengikuti tradisi yang diakui UNESCO, dengan interior oleh desainer Deirdre Renniers "
            "yang memadukan kerajinan teak klasik dengan kemewahan modern yang bersahaja. Masuk dalam TIME's "
            "World's Greatest Places, Celestia menawarkan tujuh kabin luas, ber-AC, dan en-suite untuk hingga 14 "
            "tamu, setiap hidangan diracik oleh chef terlatih Michelin, dirawat oleh 17 kru — tersedia eksklusif "
            "untuk private charter."),
        "facilities_short": L(
            "An outdoor shower, high-speed Starlink Wi-Fi, a 55\" LED TV with movie projector, and JBL speakers "
            "in every stateroom, plus an exceptional range of water toys — kayaks, paddleboards, wakeboard, "
            "waterski, an underwater scooter, snorkelling and diving equipment with complimentary Nitrox — with "
            "3 tenders, a beach club and BBQ setup at selected locations.",
            "Shower outdoor, Wi-Fi Starlink berkecepatan tinggi, TV LED 55\" dengan proyektor film, serta speaker "
            "JBL di setiap kabin, ditambah ragam wahana air yang lengkap — kayak, paddleboard, wakeboard, "
            "waterski, underwater scooter, peralatan snorkeling dan diving dengan Nitrox gratis — dilengkapi 3 "
            "tender, beach club, dan BBQ setup di lokasi-lokasi terpilih."),
        "cabins": [
            {"photos": ["master-1", "master-2", "master-3", "master-4", "master-5"],
             "name": L("Master Stateroom (Main Deck)", "Master Stateroom (Dek Utama)"), "count": 1,
             "features": [L("King Bed + 2 Bunk Beds", "Ranjang King + 2 Ranjang Bunk"), L("Main Deck", "Dek Utama"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
            {"photos": ["owners-1", "owners-2", "owners-3", "owners-bath-1", "owners-bath-2", "owners-terrace"],
             "name": L("Owner's Staterooms (Upper Deck)", "Owner's Staterooms (Dek Atas)"), "count": 2,
             "features": [L("King Bed", "Ranjang King"), L("Private Terrace & Panoramic Windows", "Teras Pribadi & Jendela Panorama"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
            {"photos": ["deluxe-queen-1", "deluxe-queen-bath"],
             "name": L("Deluxe Stateroom - Queen (Lower Deck)", "Deluxe Stateroom - Queen (Dek Bawah)"), "count": 2,
             "features": [L("Queen Bed", "Ranjang Queen"), L("Lower Deck", "Dek Bawah"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
            {"photos": ["deluxe-twin-1", "deluxe-twin-2", "deluxe-twin-3", "deluxe-twin-4"],
             "name": L("Deluxe Stateroom - Twin (Lower Deck)", "Deluxe Stateroom - Twin (Dek Bawah)"), "count": 2,
             "features": [L("Twin Beds", "Ranjang Twin"), L("Lower Deck", "Dek Bawah"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Phinisi Yacht", "Kapal Phinisi")),
            (L("Dimension", "Dimensi"), "45 m x 8.6 m"),
            (L("Engine", "Mesin"), L("Yanmar Marine Diesel, 405 HP", "Yanmar Marine Diesel, 405 HP")),
            (L("Cruising Speed", "Kecepatan Jelajah"), "10 Knots"),
            (L("Crew", "Kru"), "17"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter Only", "Hanya Private Charter")),
        ],
        "seasons": [
            (L("2027", "2027"), "", "USD 14,000", None),
            (L("2028", "2028"), "", "USD 15,000", None),
        ],
        "price_vat_note": True,
        "price_note": L(
            "Private charter of the entire vessel with 7 staterooms, sleeping a maximum of 14 guests.",
            "Private charter kapal secara penuh dengan 7 kabin, menampung maksimal 14 tamu."),
        "faq": [
            (L("What is Celestia?", "Apa itu Celestia?"),
             L("Celestia is a 45-metre Phinisi yacht, hand-built in Bulukumba and inspired by Indonesia's rich "
               "maritime heritage. Traditional teak craftsmanship is refined with modern, understated luxury, "
               "creating a distinctive setting for exploring Indonesia by sea.",
               "Celestia adalah kapal Phinisi sepanjang 45 meter, dibangun tangan di Bulukumba dan terinspirasi "
               "oleh warisan maritim Indonesia yang kaya. Kerajinan teak tradisional disempurnakan dengan "
               "kemewahan modern yang bersahaja, menciptakan suasana khas untuk menjelajahi Indonesia lewat laut.")),
            (L("How many guests can Celestia accommodate?", "Berapa jumlah tamu yang dapat ditampung Celestia?"),
             L("Celestia welcomes up to 14 guests across seven spacious, en-suite and air-conditioned staterooms.",
               "Celestia menampung hingga 14 tamu di tujuh kabin yang luas, en-suite, dan ber-AC.")),
            (L("What is the stateroom configuration?", "Bagaimana konfigurasi kabinnya?"),
             L("Celestia features one Master Stateroom, two Owner's Staterooms and four Deluxe Staterooms, with "
               "seven en-suite bathrooms in total.",
               "Celestia memiliki satu Master Stateroom, dua Owner's Staterooms, dan empat Deluxe Staterooms, "
               "dengan tujuh kamar mandi en-suite secara keseluruhan.")),
            (L("Is Celestia suitable for families, couples and groups of friends?",
               "Apakah Celestia cocok untuk keluarga, pasangan, dan kelompok teman?"),
             L("Yes. With a variety of spacious stateroom configurations and generous shared spaces, Celestia is "
               "designed to accommodate families, couples and groups of friends travelling together.",
               "Ya. Dengan beragam konfigurasi kabin yang luas dan ruang bersama yang lapang, Celestia dirancang "
               "untuk menampung keluarga, pasangan, dan kelompok teman yang bepergian bersama.")),
            (L("Is Celestia available for shared trips?", "Apakah Celestia tersedia untuk perjalanan berbagi (shared trip)?"),
             L("No. Celestia is exclusively available for private charter, allowing every itinerary and onboard "
               "experience to be tailored around your group.",
               "Tidak. Celestia hanya tersedia untuk private charter, sehingga setiap itinerary dan pengalaman "
               "di kapal dapat disesuaikan sepenuhnya untuk grup Anda.")),
            (L("How many crew members are onboard?", "Berapa jumlah kru di kapal?"),
             L("A professional crew of 17 delivers full-service hospitality throughout your journey.",
               "Kru profesional berjumlah 17 orang memberikan pelayanan penuh sepanjang perjalanan Anda.")),
            (L("What makes a Celestia journey unique?", "Apa yang membuat perjalanan bersama Celestia begitu istimewa?"),
             L("Celestia brings together Indonesia's traditional Phinisi craftsmanship, modern comfort and "
               "highly personalised hospitality. Hand-built by Bulukumba boatbuilders and guided by "
               "UNESCO-recognised traditions, she offers a distinctive way to experience Indonesia's extraordinary "
               "waters. Featured among TIME's World's Greatest Places, Celestia invites you to discover Indonesia "
               "from a different perspective — at your own pace, surrounded by the sea.",
               "Celestia memadukan kerajinan Phinisi tradisional Indonesia, kenyamanan modern, dan pelayanan yang "
               "sangat personal. Dibangun tangan oleh pengrajin kapal Bulukumba dan mengikuti tradisi yang diakui "
               "UNESCO, Celestia menawarkan cara khas untuk menjelajahi perairan Indonesia yang luar biasa. Masuk "
               "dalam TIME's World's Greatest Places, Celestia mengajak Anda menjelajahi Indonesia dari perspektif "
               "yang berbeda — dengan ritme Anda sendiri, dikelilingi lautan.")),
            (L("What dining experience can I expect aboard Celestia?",
               "Pengalaman bersantap seperti apa yang bisa saya nikmati di Celestia?"),
             L("Every meal aboard Celestia is a journey through flavour and artistry, with freshly prepared "
               "meals and snacks designed by our Michelin-trained chef.",
               "Setiap hidangan di Celestia adalah perjalanan rasa dan seni, dengan hidangan dan camilan segar "
               "yang dirancang oleh chef kami yang terlatih Michelin.")),
            (L("Can dietary requirements be accommodated?", "Apakah kebutuhan diet khusus dapat diakomodasi?"),
             L("Yes. Our culinary team can accommodate dietary requirements in most circumstances. Please share "
               "your requirements with us in advance so we can prepare accordingly.",
               "Ya. Tim kuliner kami dapat mengakomodasi kebutuhan diet khusus pada sebagian besar kasus. Mohon "
               "sampaikan kebutuhan Anda kepada kami sebelumnya agar dapat kami persiapkan.")),
            (L("Can special food requests be arranged?", "Bisakah permintaan makanan khusus diatur?"),
             L("Yes. Special food requests can be arranged with advance notice, subject to availability. We "
               "recommend sharing specific requests six to eight weeks before departure.",
               "Bisa. Permintaan makanan khusus dapat diatur dengan pemberitahuan sebelumnya, tergantung "
               "ketersediaan. Kami menyarankan menyampaikan permintaan khusus enam hingga delapan minggu sebelum "
               "keberangkatan.")),
            (L("What beverages are included in the charter?", "Minuman apa saja yang termasuk dalam charter?"),
             L("Your charter includes free-flowing soft drinks, tea, coffee, house wine and local beer.",
               "Charter Anda sudah termasuk minuman ringan, teh, kopi, house wine, dan bir lokal tanpa batas.")),
            (L("Can I request specific wines or spirits?", "Bisakah saya meminta wine atau spirit tertentu?"),
             L("Yes. Preferred wines, spirits and other beverage requests can be arranged in advance, subject to "
               "availability. We recommend sharing specific requests six to eight weeks before departure.",
               "Bisa. Permintaan wine, spirit, atau minuman lain yang diinginkan dapat diatur sebelumnya, "
               "tergantung ketersediaan. Kami menyarankan menyampaikan permintaan khusus enam hingga delapan "
               "minggu sebelum keberangkatan.")),
            (L("Is there a corkage fee?", "Apakah ada biaya corkage?"),
             L("No corkage fee applies.", "Tidak ada biaya corkage yang berlaku.")),
            (L("What coffee is served onboard?", "Kopi apa yang disajikan di kapal?"),
             L("Celestia features an espresso machine and serves Carpenter House Blend, a combination of Bajawa "
               "Arabica and Solo Robusta.",
               "Celestia dilengkapi mesin espresso dan menyajikan Carpenter House Blend, perpaduan Bajawa "
               "Arabica dan Solo Robusta.")),
            (L("What diving facilities are available onboard?", "Fasilitas diving apa saja yang tersedia di kapal?"),
             L("Celestia offers onboard scuba diving with professional dive support, ScubaPro equipment, seven "
               "dive computers and complimentary Nitrox for certified divers.",
               "Celestia menawarkan scuba diving di kapal dengan dukungan dive profesional, peralatan ScubaPro, "
               "tujuh dive computer, dan Nitrox gratis untuk penyelam bersertifikat.")),
            (L("Can I try diving for the first time aboard Celestia?",
               "Bisakah saya mencoba diving untuk pertama kali di Celestia?"),
             L("Yes. Introductory dives are available at no additional charge, allowing guests to discover the "
               "underwater world with guidance from our dive professionals.",
               "Bisa. Dive pengenalan tersedia tanpa biaya tambahan, sehingga tamu dapat menjelajahi dunia bawah "
               "laut dengan bimbingan dive profesional kami.")),
            (L("What diving equipment is available?", "Peralatan diving apa saja yang tersedia?"),
             L("ScubaPro diving equipment is available onboard, including BCDs from XXS to XL and 3mm long "
               "wetsuits from XS to XL. Seven dive computers are also available for guest use.",
               "Peralatan diving ScubaPro tersedia di kapal, termasuk BCD ukuran XXS hingga XL dan wetsuit "
               "panjang 3mm ukuran XS hingga XL. Tujuh dive computer juga tersedia untuk digunakan tamu.")),
            (L("Is Nitrox available?", "Apakah Nitrox tersedia?"),
             L("Yes. Nitrox is complimentary for certified divers.", "Ya. Nitrox tersedia gratis untuk penyelam bersertifikat.")),
            (L("What are the diving conditions like in Indonesia?", "Bagaimana kondisi diving di Indonesia?"),
             L("Conditions vary depending on the destination, dive site and season. Our dive professionals "
               "select sites and timing according to local conditions, tides and each guest's experience, with a "
               "detailed briefing provided before each dive.",
               "Kondisi bervariasi tergantung destinasi, titik penyelaman, dan musim. Dive profesional kami "
               "memilih lokasi dan waktu sesuai kondisi setempat, pasang surut, dan pengalaman masing-masing "
               "tamu, dengan briefing rinci sebelum setiap penyelaman.")),
            (L("Can I go snorkelling while other guests are diving?",
               "Bisakah saya snorkeling sementara tamu lain diving?"),
             L("Yes, where conditions and the day's itinerary permit. Snorkelling can be arranged with support "
               "from the dive professionals, while a tender remains nearby for guests' comfort and safety.",
               "Bisa, selama kondisi dan itinerary hari itu memungkinkan. Snorkeling dapat diatur dengan dukungan "
               "dive profesional, sementara satu tender tetap siaga di dekatnya demi kenyamanan dan keamanan "
               "tamu.")),
            (L("Is snorkelling equipment included?", "Apakah peralatan snorkeling termasuk?"),
             L("Yes. Snorkelling equipment is included as part of the onboard water activities and equipment.",
               "Ya. Peralatan snorkeling termasuk sebagai bagian dari aktivitas dan peralatan air di kapal.")),
            (L("Can diving courses be arranged during the charter?", "Bisakah kursus diving diatur selama charter?"),
             L("Yes. Diving courses may be arranged with advance planning. Any required online learning, "
               "examinations or confined-water sessions must be completed before the charter begins.",
               "Bisa. Kursus diving dapat diatur dengan perencanaan sebelumnya. Pembelajaran daring, ujian, atau "
               "sesi confined-water yang diperlukan harus diselesaikan sebelum charter dimulai.")),
            (L("What massage treatments are included?", "Perawatan pijat apa saja yang termasuk?"),
             L("Guests enjoy three one-hour massage sessions each day, to be distributed among all passengers. "
               "Signature Balinese and Swedish massages are available.",
               "Tamu menikmati tiga sesi pijat satu jam setiap hari, dibagi di antara seluruh penumpang. "
               "Tersedia pijat khas Bali dan Swedia.")),
            (L("Can additional massage treatments be arranged?", "Bisakah perawatan pijat tambahan diatur?"),
             L("Yes. Additional massage treatments and styles may be arranged upon request, subject to availability.",
               "Bisa. Perawatan dan jenis pijat tambahan dapat diatur atas permintaan, tergantung ketersediaan.")),
            (L("Where can I enjoy a massage?", "Di mana saya bisa menikmati pijat?"),
             L("Massage treatments can be enjoyed in selected larger staterooms or in a peaceful setting on deck.",
               "Perawatan pijat dapat dinikmati di beberapa kabin yang lebih luas atau di suasana tenang di dek "
               "kapal.")),
            (L("Is there a dedicated spa onboard?", "Apakah ada spa khusus di kapal?"),
             L("Celestia does not have a dedicated spa room. Instead, treatments can be arranged in selected "
               "staterooms or on deck, allowing guests to relax surrounded by the sea.",
               "Celestia tidak memiliki ruang spa khusus. Sebagai gantinya, perawatan dapat diatur di "
               "kabin-kabin tertentu atau di dek, sehingga tamu dapat bersantai dikelilingi lautan.")),
            (L("What water activities are included?", "Aktivitas air apa saja yang termasuk?"),
             L("Guests have complimentary use of Celestia's extensive collection of water toys and equipment, "
               "including 2 kayaks (one regular and one transparent), 3 stand-up paddleboards, wakeboard, water "
               "skis, a towable tube, inflatable toys, an underwater scooter, snorkelling and scuba diving "
               "equipment, and fishing equipment. All activities are subject to weather, sea conditions and "
               "local regulations.",
               "Tamu dapat menggunakan secara gratis koleksi lengkap wahana dan peralatan air Celestia, termasuk "
               "2 kayak (satu reguler dan satu transparan), 3 paddleboard, wakeboard, waterski, towable tube, "
               "mainan tiup, underwater scooter, peralatan snorkeling dan scuba diving, serta peralatan "
               "memancing. Seluruh aktivitas tergantung cuaca, kondisi laut, dan regulasi setempat.")),
            (L("Are activities and excursions included?", "Apakah aktivitas dan ekskursi termasuk?"),
             L("Yes. Activities and excursions planned as part of your itinerary are included in the charter.",
               "Ya. Aktivitas dan ekskursi yang direncanakan sebagai bagian dari itinerary Anda sudah termasuk "
               "dalam charter.")),
            (L("Is fishing equipment available?", "Apakah peralatan memancing tersedia?"),
             L("Yes. Fishing equipment is available onboard, including trolling rods, reels and a basic "
               "assortment of fishing tackle.",
               "Ya. Peralatan memancing tersedia di kapal, termasuk joran trolling, reel, dan perlengkapan "
               "pancing dasar.")),
            (L("Is there equipment for beach activities?", "Apakah ada perlengkapan untuk aktivitas pantai?"),
             L("Yes. Celestia can arrange beach setups with umbrellas, games and BBQ equipment.",
               "Ya. Celestia dapat mengatur beach setup lengkap dengan payung, permainan, dan peralatan BBQ.")),
            (L("Are yoga mats available?", "Apakah matras yoga tersedia?"),
             L("Yes. Yoga mats are available onboard.", "Ya. Matras yoga tersedia di kapal.")),
            (L("Are board and card games available?", "Apakah board game dan kartu tersedia?"),
             L("Yes. A selection of board and card games is available, including chess, Monopoly, Scrabble, "
               "Poker, Uno and playing cards.",
               "Ya. Tersedia pilihan board game dan permainan kartu, termasuk catur, Monopoli, Scrabble, Poker, "
               "Uno, dan kartu remi.")),
            (L("Are books available onboard?", "Apakah buku tersedia di kapal?"),
             L("Yes. A selection of books is available in the saloon, including marine and fish identification books.",
               "Ya. Tersedia pilihan buku di ruang saloon, termasuk buku identifikasi biota laut dan ikan.")),
            (L("Is Wi-Fi available onboard?", "Apakah Wi-Fi tersedia di kapal?"),
             L("Yes. Complimentary high-speed Wi-Fi powered by Starlink is available onboard. As Celestia sails "
               "through remote areas, connection quality may occasionally vary depending on location and "
               "weather conditions.",
               "Ya. Wi-Fi berkecepatan tinggi bertenaga Starlink tersedia gratis di kapal. Karena Celestia "
               "berlayar di area terpencil, kualitas koneksi dapat sesekali bervariasi tergantung lokasi dan "
               "cuaca.")),
            (L("Are international power sockets available?", "Apakah stop kontak internasional tersedia?"),
             L("Yes. International power sockets and USB charging points are available in the staterooms.",
               "Ya. Stop kontak internasional dan titik pengisian USB tersedia di setiap kabin.")),
            (L("Is there a TV onboard?", "Apakah ada TV di kapal?"),
             L("Yes. A 55-inch LED TV is available in the saloon.", "Ya. TV LED 55 inci tersedia di ruang saloon.")),
            (L("Is a projector available?", "Apakah proyektor tersedia?"),
             L("Yes. An onboard movie projector and screen are available in the saloon.",
               "Ya. Proyektor film dan layar tersedia di ruang saloon.")),
            (L("Can I connect my own device to a speaker?", "Bisakah saya menyambungkan perangkat saya ke speaker?"),
             L("Yes. Portable JBL speakers are available in each stateroom and can be connected via Bluetooth.",
               "Bisa. Speaker JBL portabel tersedia di setiap kabin dan dapat disambungkan melalui Bluetooth.")),
            (L("Is karaoke available?", "Apakah karaoke tersedia?"),
             L("Yes. Karaoke microphones are available for use with the onboard JBL PartyBox.",
               "Ya. Mikrofon karaoke tersedia untuk digunakan bersama JBL PartyBox di kapal.")),
            (L("Are films available onboard?", "Apakah film tersedia di kapal?"),
             L("Yes. A selection of films is available for guests to enjoy.",
               "Ya. Tersedia pilihan film untuk dinikmati para tamu.")),
            (L("Is air conditioning available?", "Apakah AC tersedia?"),
             L("Yes. All staterooms and the saloon are air-conditioned.", "Ya. Seluruh kabin dan ruang saloon dilengkapi AC.")),
            (L("Is laundry service available?", "Apakah layanan laundry tersedia?"),
             L("Yes. Complimentary personal laundry service is available throughout your voyage.",
               "Ya. Layanan laundry pribadi gratis tersedia sepanjang perjalanan Anda.")),
            (L("What amenities are provided in the staterooms?", "Perlengkapan apa saja yang disediakan di kabin?"),
             L("Stateroom amenities include shower gel, shampoo, conditioner, hand soap, body lotion and "
               "complimentary reef-safe sunscreen.",
               "Perlengkapan kabin meliputi shower gel, sampo, kondisioner, sabun tangan, body lotion, dan tabir "
               "surya ramah terumbu karang gratis.")),
            (L("Are beach hats provided?", "Apakah topi pantai disediakan?"),
             L("Yes. Each guest receives a Celestia baseball cap during the charter.",
               "Ya. Setiap tamu menerima topi baseball Celestia selama charter.")),
            (L("Is there an outdoor shower?", "Apakah ada shower outdoor?"),
             L("Yes. An outdoor shower is available onboard.", "Ya. Shower outdoor tersedia di kapal.")),
            (L("Are binoculars available?", "Apakah teropong tersedia?"),
             L("Yes. Binoculars are available for wildlife and island viewing.",
               "Ya. Teropong tersedia untuk mengamati satwa liar dan pemandangan pulau.")),
            (L("How can I settle onboard extras?", "Bagaimana cara menyelesaikan biaya tambahan di kapal?"),
             L("Any onboard extras may be settled before disembarkation by cash or card. Applicable card "
               "processing fees may apply.",
               "Biaya tambahan di kapal dapat diselesaikan sebelum turun kapal melalui tunai atau kartu. Biaya "
               "proses kartu yang berlaku mungkin dikenakan.")),
            (L("Can I make special requests for my journey?", "Bisakah saya membuat permintaan khusus untuk perjalanan saya?"),
             L("Absolutely. From dining preferences and beverages to activities and special arrangements, our "
               "team will be pleased to help personalise your experience. We recommend sharing special requests "
               "as early as possible so we have time to prepare every detail.",
               "Tentu saja. Mulai dari preferensi hidangan dan minuman hingga aktivitas dan pengaturan khusus, "
               "tim kami dengan senang hati membantu mempersonalisasi pengalaman Anda. Kami menyarankan "
               "menyampaikan permintaan khusus sedini mungkin agar kami punya waktu mempersiapkan setiap "
               "detail.")),
            (L("When should I share special requests?", "Kapan sebaiknya saya menyampaikan permintaan khusus?"),
             L("We recommend sharing special food, beverage and activity requests six to eight weeks before "
               "departure. This allows our team sufficient time to make the necessary arrangements and source "
               "special items where possible.",
               "Kami menyarankan menyampaikan permintaan khusus makanan, minuman, dan aktivitas enam hingga "
               "delapan minggu sebelum keberangkatan. Ini memberi tim kami cukup waktu untuk mempersiapkan dan "
               "mencari item khusus bila memungkinkan.")),
            (L("Do diving guests require insurance?", "Apakah tamu yang diving memerlukan asuransi?"),
             L("Yes. Guests participating in diving are required to hold valid diving insurance. Our team will "
               "be pleased to assist if guidance is needed.",
               "Ya. Tamu yang mengikuti diving wajib memiliki asuransi diving yang berlaku. Tim kami dengan "
               "senang hati membantu bila diperlukan panduan.")),
            (L("Are airport and hotel transfers included?", "Apakah transfer bandara dan hotel termasuk?"),
             L("Yes. Return transfers to and from your hotel or airport are included in your charter.",
               "Ya. Transfer pulang-pergi dari dan ke hotel atau bandara Anda sudah termasuk dalam charter.")),
            (L("Are national park fees included?", "Apakah biaya taman nasional termasuk?"),
             L("Yes. National park fees are included in your charter.",
               "Ya. Biaya taman nasional sudah termasuk dalam charter Anda.")),
            (L("Is an expedition leader included?", "Apakah expedition leader termasuk?"),
             L("Yes. An expedition leader accompanies your journey as part of the Celestia experience.",
               "Ya. Seorang expedition leader mendampingi perjalanan Anda sebagai bagian dari pengalaman "
               "Celestia.")),
        ],
        "inclusions": [
            L("Freshly prepared meals and snacks designed by a Michelin-trained chef",
              "Hidangan dan camilan segar yang dirancang oleh chef terlatih Michelin"),
            L("Fully crewed boat", "Kapal dengan kru lengkap"),
            L("Use of all water toys aboard, including water skis, wakeboard, paddleboards, kayaks, snorkels, "
              "scuba diving equipment, inflatable toys and an underwater scooter",
              "Penggunaan seluruh wahana air di kapal, termasuk waterski, wakeboard, paddleboard, kayak, "
              "snorkel, peralatan scuba diving, mainan tiup, dan underwater scooter"),
            L("Free-flow / unlimited soft drinks, tea, coffee, house wine and local beer",
              "Minuman ringan, teh, kopi, house wine, dan bir lokal tanpa batas"),
            L("Activities and excursions planned on the schedule", "Aktivitas dan ekskursi sesuai jadwal"),
            L("Dive equipment and a dive master aboard", "Peralatan diving dan dive master di kapal"),
            L("Nitrox for certified divers", "Nitrox untuk penyelam bersertifikat"),
            L("Return transfers from and to hotel/airport", "Transfer pulang-pergi dari/ke hotel-bandara"),
            L("Wi-Fi powered by Starlink", "Wi-Fi bertenaga Starlink"),
            L("3 sessions of 1-hour massage therapy per day, distributed among all passengers",
              "3 sesi pijat 1 jam per hari, dibagi di antara seluruh penumpang"),
            L("National park fees", "Biaya taman nasional"),
            L("Expedition leader", "Expedition leader"),
        ],
        "exclusions": [
            L("Alcoholic beverages other than free-flow house wine & local beer",
              "Minuman beralkohol selain house wine dan bir lokal tanpa batas"),
            L("Travel & dive insurance", "Asuransi perjalanan & diving"),
            L("Gratuities for the crew (customarily 10-15% of total charter fee)",
              "Gratuitas untuk kru (umumnya 10-15% dari total biaya charter)"),
            L("Fuel surcharge when indicated", "Biaya tambahan bahan bakar bila diberlakukan"),
            L("Accommodations before and after the cruise", "Akomodasi sebelum dan sesudah pelayaran"),
            L("Dive certification", "Sertifikasi diving"),
            L("Dive computer", "Dive computer"),
            L("Additional massage therapy (USD 60 / hour)", "Pijat tambahan (USD 60 / jam)"),
        ],
        "gallery": ["vessel-exterior",
                    "master-1", "master-2", "master-3", "master-4", "master-5",
                    "owners-1", "owners-2", "owners-3", "owners-bath-1", "owners-bath-2", "owners-terrace",
                    "deluxe-queen-1", "deluxe-queen-bath",
                    "deluxe-twin-1", "deluxe-twin-2", "deluxe-twin-3", "deluxe-twin-4",
                    "dive-briefing"],
    },
}
