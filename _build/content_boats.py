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
            "A private spa room, sauna, jacuzzi and gym, a bar with indoor and outdoor dining areas, and lounges "
            "and a sun-bathing area, plus an extensive range of water sports equipment, wellness and entertainment "
            "facilities, and board games — all included in your charter. Every cabin also has universal power "
            "sockets with USB-C and USB-A.",
            "Ruang spa pribadi, sauna, jacuzzi, dan gym, bar dengan ruang makan indoor & outdoor, serta lounge dan "
            "area berjemur, ditambah ragam peralatan olahraga air, fasilitas wellness dan hiburan, serta board game "
            "yang lengkap — semuanya termasuk dalam charter Anda. Setiap kabin juga dilengkapi stop kontak "
            "universal dengan USB-C dan USB-A."),
        "facilities_groups": [
            (L("Water Sports Equipment", "Peralatan Olahraga Air"), [
                L("2 × Sea Scooters / Seabobs", "2 × Sea Scooter / Seabob"),
                L("2 × Sublue", "2 × Sublue"),
                L("2 × eFoils", "2 × eFoil"),
                L("2 × Stand-Up Paddle Boards", "2 × Stand-Up Paddle Board"),
                L("2 × Kayaks", "2 × Kayak"),
                L("1 × Towable Seat", "1 × Towable Seat"),
                L("1 × Towable Donut", "1 × Towable Donut"),
                L("1 × Waterski Set", "1 × Set Waterski"),
                L("1 × Wakeboard", "1 × Wakeboard"),
                L("Diving Equipment", "Peralatan Diving"),
                L("Snorkelling Equipment", "Peralatan Snorkeling"),
                L("2 × Fishing Sets", "2 × Set Memancing"),
                L("12 × Activity Life Jackets", "12 × Jaket Pelampung"),
                L("1 × Inflatable Pool — 500 sq ft", "1 × Kolam Tiup — 500 sq ft"),
                L("1 × Inflatable Bridge-Deck Slide", "1 × Perosotan Tiup Bridge-Deck"),
                L("1 × Inflatable Cabana", "1 × Cabana Tiup"),
                L("1 × Inflatable XXL Sunbed", "1 × Sunbed Tiup XXL"),
                L("2 × Standard Sunbeds", "2 × Sunbed Standar"),
                L("1 × Inflatable Platform", "1 × Platform Tiup"),
                L("1 × Inflatable Climbing Slide", "1 × Climbing Slide Tiup"),
            ]),
            (L("Wellness & Entertainment", "Wellness & Hiburan"), [
                L("1 × Electric Bike", "1 × Sepeda Listrik"),
                L("1 × Multi-Function Workout Machine", "1 × Alat Olahraga Multi-Fungsi"),
                L("1 × Workout Bench", "1 × Bangku Olahraga"),
                L("10 × Free Weights (2–10 kg)", "10 × Free Weight (2–10 kg)"),
                L("8 × Yoga Mats", "8 × Matras Yoga"),
                L("1 × Boxing Set", "1 × Set Tinju"),
                L("1 × Massage Table", "1 × Meja Pijat"),
                L("1 × Sauna", "1 × Sauna"),
                L("1 × PS5", "1 × PS5"),
                L("1 × Projector", "1 × Proyektor"),
                L("1 × Portable Screen", "1 × Layar Portabel"),
                L("2 × Microphones", "2 × Mikrofon"),
                L("2 × JBL Speakers", "2 × Speaker JBL"),
                L("2 × Binoculars", "2 × Teropong"),
                L("1 × Mini Telescope", "1 × Teleskop Mini"),
            ]),
            (L("Board Games", "Board Games"), [
                L("Glass Chess Set", "Set Catur Kaca"),
                L("Catan", "Catan"),
                L("Codenames", "Codenames"),
                L("Playing Cards", "Kartu Remi"),
                L("Werewolf", "Werewolf"),
                L("UNO", "UNO"),
                L("Monopoly Deal", "Monopoly Deal"),
                L("Poker", "Poker"),
            ]),
        ],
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
        "gallery": [f"{i:02d}" for i in [1, 2, 3, 4, 5, 6, 12, 13, 14, 18, 19, 20]],
    },
    "silolona": {
        "crew": "17",
        "destination": L("Komodo National Park, Raja Ampat & Spice Islands",
                          "Taman Nasional Komodo, Raja Ampat & Kepulauan Rempah"),
        "depart": L("Departs Labuan Bajo (May\u2013Sep) or Banda / Raja Ampat / Cenderawasih Bay (Oct\u2013Apr)",
                     "Berangkat dari Labuan Bajo (Mei\u2013Sep) atau Banda / Raja Ampat / Teluk Cenderawasih (Okt\u2013Apr)"),
        "about": L(
            "Launched in July 2004 and built by master Konjo boat builders to German Lloyd specifications, "
            "Silolona is a 50-metre traditional gaff-rig phinisi that has sailed the Indonesian archipelago for "
            "over two decades. Fully air-conditioned throughout, she comfortably hosts up to 10 guests across 3 "
            "king suites and 2 double suites, cared for by a crew of 17 including a dedicated trip leader. Her "
            "cruising grounds shift with the seasons — Komodo National Park, Flores and Sumba from May to "
            "September, then West Papua's Raja Ampat and Cenderawasih Bay from October to April.",
            "Diluncurkan pada Juli 2004 dan dibangun oleh para Konjo boat builders ahli sesuai spesifikasi German "
            "Lloyd, Silolona adalah phinisi gaff rig tradisional sepanjang 50 meter yang telah berlayar di "
            "nusantara selama lebih dari dua dekade. Ber-AC penuh di seluruh kapal, Silolona menampung hingga 10 "
            "tamu dengan nyaman di 3 king suite dan 2 double suite, dirawat oleh kru berjumlah 17 orang termasuk "
            "trip leader khusus. Area jelajahnya berpindah mengikuti musim — Taman Nasional Komodo, Flores, dan "
            "Sumba dari Mei hingga September, lalu Raja Ampat dan Teluk Cenderawasih di Papua Barat dari Oktober "
            "hingga April."),
        "facilities_short": L(
            "Days on board are spent diving, waterskiing, wakeboarding, kayaking, sport fishing, stand-up "
            "paddleboarding and snorkelling, with a full range of water toys and tenders on hand — two 6-metre "
            "RIB tenders and one 5-metre RIB keep every excursion within easy reach. Evenings bring exquisite "
            "multi-course dining inspired by local Indonesian ingredients, and an onboard spa and massage "
            "retreat with ocean views rounds out the experience.",
            "Hari-hari di kapal diisi dengan diving, waterskiing, wakeboarding, kayaking, memancing, stand-up "
            "paddleboarding, dan snorkeling, dengan ragam wahana air dan tender yang lengkap — dua tender RIB 6 "
            "meter dan satu RIB 5 meter memudahkan setiap ekskursi. Malam hari diisi dengan hidangan multi-kursus "
            "istimewa yang terinspirasi dari bahan lokal Indonesia, serta spa dan pijat di kapal dengan "
            "pemandangan laut yang melengkapi pengalaman berlayar."),
        "cabins": [
            {"photos": ["cab-asmat-1", "cab-asmat-2", "cab-asmat-3", "cab-asmat-4", "cab-asmat-5"],
             "name": L("Asmat Cabin", "Kabin Asmat"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("King-Size Bed", "Ranjang King"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
            {"photos": ["cab-java-1", "cab-java-2", "cab-java-3"],
             "name": L("Java Cabin", "Kabin Java"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("King-Size Bed", "Ranjang King"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
            {"photos": ["cab-bali-1", "cab-bali-2", "cab-bali-3"],
             "name": L("Bali Cabin", "Kabin Bali"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("King-Size Bed", "Ranjang King"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
            {"photos": ["cab-sumba-1", "cab-sumba-2"],
             "name": L("Sumba Cabin", "Kabin Sumba"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("Queen-Size Bed", "Ranjang Queen"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
            {"photos": ["cab-borneo-1"],
             "name": L("Borneo Cabin", "Kabin Borneo"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("Queen-Size Bed", "Ranjang Queen"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Traditional Gaff Rig Phinisi", "Phinisi Gaff Rig Tradisional")),
            (L("Dimension", "Dimensi"), "50 m x 10 m"),
            (L("Draft", "Draft"), "3.27 m"),
            (L("Launch Year", "Tahun Peluncuran"), "2004"),
            (L("Cruising Speed", "Kecepatan Jelajah"), L("10\u201312 knots", "10\u201312 knot")),
            (L("Crew", "Kru"), "17"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter Only", "Hanya Private Charter")),
        ],
        "seasons": [
            (L("Private Charter", "Private Charter"), "", "USD 18,700", None),
        ],
        "price_note": L(
            "Rate shown is the starting nightly charter rate for up to 10 guests, subject to additional "
            "government tax and service charge (++). Repositioning fee and domestic flight required when "
            "sailing West Papua (Oct\u2013Apr).",
            "Harga yang ditampilkan adalah tarif charter malam mulai dari untuk hingga 10 tamu, belum termasuk "
            "pajak pemerintah dan service charge tambahan (++). Repositioning fee dan penerbangan domestik "
            "diperlukan saat berlayar di Papua Barat (Okt\u2013Apr)."),
        "faq": [
            (L("What type of vessel is Silolona?", "Apa jenis kapal Silolona?"),
             L("Silolona is a 50-metre traditional gaff-rig phinisi, launched in July 2004 and built by master "
               "Konjo boat builders to German Lloyd specifications.",
               "Silolona adalah phinisi gaff rig tradisional sepanjang 50 meter, diluncurkan pada Juli 2004 dan "
               "dibangun oleh Konjo boat builders ahli sesuai spesifikasi German Lloyd.")),
            (L("How many guests and cabins does Silolona have?", "Berapa jumlah tamu dan kabin di Silolona?"),
             L("Silolona accommodates up to 10 guests across 5 cabins — 3 king suites (Asmat, Java, Bali) and 2 "
               "queen suites (Sumba, Borneo) — cared for by a crew of 17.",
               "Silolona menampung hingga 10 tamu di 5 kabin — 3 king suite (Asmat, Java, Bali) dan 2 queen suite "
               "(Sumba, Borneo) — dirawat oleh 17 kru.")),
            (L("What activities are available on board?", "Aktivitas apa saja yang tersedia di kapal?"),
             L("Diving, waterskiing, wakeboarding, kayaking, sport fishing, stand-up paddleboarding and "
               "snorkelling, plus an onboard spa and massage retreat.",
               "Diving, waterskiing, wakeboarding, kayaking, memancing, stand-up paddleboarding, dan snorkeling, "
               "ditambah spa dan pijat di kapal.")),
            (L("Where does Silolona sail?", "Ke mana saja Silolona berlayar?"),
             L("Komodo National Park, Flores and Sumba from May to September (departing Labuan Bajo), then West "
               "Papua's Raja Ampat, Banda Sea and Cenderawasih Bay from October to April (repositioning fee and "
               "domestic flight required).",
               "Taman Nasional Komodo, Flores, dan Sumba dari Mei hingga September (berangkat dari Labuan Bajo), "
               "lalu Raja Ampat, Laut Banda, dan Teluk Cenderawasih di Papua Barat dari Oktober hingga April "
               "(repositioning fee dan penerbangan domestik diperlukan).")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "gallery": [f"{i:02d}" for i in range(1, 21)],
    },
    "si-datu-bua": {
        "crew": "15",
        "destination": L("Komodo National Park, Raja Ampat & Spice Islands",
                          "Taman Nasional Komodo, Raja Ampat & Kepulauan Rempah"),
        "depart": L("Departs Labuan Bajo (May\u2013Sep) or Banda / Raja Ampat / Cenderawasih Bay (Oct\u2013Apr)",
                     "Berangkat dari Labuan Bajo (Mei\u2013Sep) atau Banda / Raja Ampat / Teluk Cenderawasih (Okt\u2013Apr)"),
        "about": L(
            "Built with an ironwood hull by master Konjo boat builders to German Lloyd specifications and fully "
            "licensed as a PADI Dive Center, Si Datu Bua is a 40-metre traditional gaff-rig phinisi carrying "
            "426 sqm of sail. Fully air-conditioned throughout, she hosts up to 6 guests across 3 king suites, "
            "cared for by a crew of 15 including a dedicated trip leader. Like her sister ship Silolona, she "
            "shifts her cruising grounds with the seasons — Komodo National Park, Flores and Sumba from May to "
            "September, then West Papua's Raja Ampat and Cenderawasih Bay from October to April.",
            "Dibangun dengan hull kayu besi (ironwood) oleh para Konjo boat builders ahli sesuai spesifikasi "
            "German Lloyd dan berlisensi penuh sebagai PADI Dive Center, Si Datu Bua adalah phinisi gaff rig "
            "tradisional sepanjang 40 meter dengan luas layar 426 sqm. Ber-AC penuh di seluruh kapal, Si Datu "
            "Bua menampung hingga 6 tamu di 3 king suite, dirawat oleh kru berjumlah 15 orang termasuk trip "
            "leader khusus. Seperti kapal saudaranya Silolona, area jelajahnya berpindah mengikuti musim — "
            "Taman Nasional Komodo, Flores, dan Sumba dari Mei hingga September, lalu Raja Ampat dan Teluk "
            "Cenderawasih di Papua Barat dari Oktober hingga April."),
        "facilities_short": L(
            "A fully licensed PADI Dive Center sits alongside a full range of water toys for waterskiing, "
            "wakeboarding, kayaking, sport fishing, stand-up paddleboarding and snorkelling, with two 5.5-metre "
            "RIB tenders keeping every excursion within easy reach. Evenings bring exquisite dining and an "
            "onboard spa and massage retreat, rounding out life on board.",
            "PADI Dive Center berlisensi penuh tersedia di kapal, dilengkapi ragam wahana air untuk waterskiing, "
            "wakeboarding, kayaking, memancing, stand-up paddleboarding, dan snorkeling, dengan dua tender RIB "
            "5.5 meter yang memudahkan setiap ekskursi. Malam hari diisi dengan hidangan istimewa serta spa dan "
            "pijat di kapal yang melengkapi kehidupan di atas kapal."),
        "cabins": [
            {"photos": [f"cab-banda-{i}" for i in range(1, 10)],
             "name": L("Banda Cabin", "Kabin Banda"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("King-Size Bed", "Ranjang King"), L("Master Cabin", "Kabin Master"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Child-Friendly", "Ramah Anak")]},
            {"photos": ["cab-toradja-1", "cab-toradja-2", "cab-toradja-3", "cab-toradja-4"],
             "name": L("Toradja Cabin", "Kabin Toradja"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("King-Size Bed", "Ranjang King"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Child-Friendly", "Ramah Anak")]},
            {"photos": ["cab-celebes-1", "cab-celebes-2", "cab-celebes-3"],
             "name": L("Celebes Cabin", "Kabin Celebes"), "count": 1,
             "features": [L("2 Persons", "2 Tamu"), L("King-Size Bed", "Ranjang King"), L("Panoramic View", "Pemandangan Panorama"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Child-Friendly", "Ramah Anak")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Traditional Gaff Rig Phinisi", "Phinisi Gaff Rig Tradisional")),
            (L("Hull", "Hull"), L("Ironwood", "Kayu Besi (Ironwood)")),
            (L("Dimension", "Dimensi"), "40 m x 8.65 m"),
            (L("Draft", "Draft"), "2.78 m"),
            (L("Sail Area", "Luas Layar"), "426 sqm"),
            (L("Cruising Speed", "Kecepatan Jelajah"), "10 knots"),
            (L("Crew", "Kru"), "15"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter Only", "Hanya Private Charter")),
        ],
        "seasons": [
            (L("Private Charter", "Private Charter"), "", "USD 12,500", None),
        ],
        "price_note": L(
            "Rate shown is the starting nightly charter rate for up to 6 guests, subject to additional "
            "government tax and service charge (++). Repositioning fee and domestic flight required when "
            "sailing West Papua (Oct\u2013Apr).",
            "Harga yang ditampilkan adalah tarif charter malam mulai dari untuk hingga 6 tamu, belum termasuk "
            "pajak pemerintah dan service charge tambahan (++). Repositioning fee dan penerbangan domestik "
            "diperlukan saat berlayar di Papua Barat (Okt\u2013Apr)."),
        "faq": [
            (L("What type of vessel is Si Datu Bua?", "Apa jenis kapal Si Datu Bua?"),
             L("Si Datu Bua is a 40-metre traditional gaff-rig phinisi with an ironwood hull, built by master "
               "Konjo boat builders to German Lloyd specifications and fully licensed as a PADI Dive Center.",
               "Si Datu Bua adalah phinisi gaff rig tradisional sepanjang 40 meter dengan hull kayu besi "
               "(ironwood), dibangun oleh Konjo boat builders ahli sesuai spesifikasi German Lloyd dan "
               "berlisensi penuh sebagai PADI Dive Center.")),
            (L("How many guests and cabins does Si Datu Bua have?", "Berapa jumlah tamu dan kabin di Si Datu Bua?"),
             L("Si Datu Bua accommodates up to 6 guests across 3 king suites — Banda (master), Toradja and "
               "Celebes — cared for by a crew of 15; extra beds are available in every cabin for up to 9 guests.",
               "Si Datu Bua menampung hingga 6 tamu di 3 king suite — Banda (master), Toradja, dan Celebes — "
               "dirawat oleh 15 kru; extra bed tersedia di setiap kabin untuk hingga 9 tamu.")),
            (L("What activities are available on board?", "Aktivitas apa saja yang tersedia di kapal?"),
             L("A fully licensed PADI Dive Center plus waterskiing, wakeboarding, kayaking, sport fishing, "
               "stand-up paddleboarding and snorkelling, with an onboard spa and massage retreat.",
               "PADI Dive Center berlisensi penuh ditambah waterskiing, wakeboarding, kayaking, memancing, "
               "stand-up paddleboarding, dan snorkeling, serta spa dan pijat di kapal.")),
            (L("Where does Si Datu Bua sail?", "Ke mana saja Si Datu Bua berlayar?"),
             L("Komodo National Park, Flores and Sumba from May to September (departing Labuan Bajo), then West "
               "Papua's Raja Ampat, Banda Sea and Cenderawasih Bay from October to April (repositioning fee and "
               "domestic flight required).",
               "Taman Nasional Komodo, Flores, dan Sumba dari Mei hingga September (berangkat dari Labuan Bajo), "
               "lalu Raja Ampat, Laut Banda, dan Teluk Cenderawasih di Papua Barat dari Oktober hingga April "
               "(repositioning fee dan penerbangan domestik diperlukan).")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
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
        "gallery": ["sundeck-dining-day", "sundeck-dining-sunset", "spa-room",
                    "bar-closeup", "lounge-bar-dining", "deck-lounge-view", "beach-dinner", "pool-aerial",
                    "chess-lounge", "pool-aerial-jump", "jacuzzi-deck", "kayaking", "aerial-top-view",
                    "exterior-side", "aerial-deck-pool"],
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
            {"photos": ["deluxe-queen-1", "deluxe-queen-bath", "deluxe-twin-1", "deluxe-twin-2",
                        "deluxe-twin-3", "deluxe-twin-4"],
             "name": L("Deluxe Stateroom (Lower Deck)", "Deluxe Stateroom (Dek Bawah)"), "count": 4,
             "features": [L("Queen or Twin Bed", "Ranjang Queen atau Twin"), L("Lower Deck", "Dek Bawah"),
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
            (L("2026", "2026"), "", "USD 13,500", None),
            (L("2027", "2027"), "", "USD 14,000", None),
            (L("2028", "2028"), "", "USD 15,000", None),
        ],
        "vat_percent": 11,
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
        "gallery": ["vessel-1", "vessel-2", "exterior-1", "exterior-2", "exterior-3", "exterior-4",
                    "lifestyle-sunbathe", "lifestyle-bowsprit", "sundeck-lounge", "beach-umbrella",
                    "beach-ceremony", "beach-dinner", "beach-massage", "snorkel-jellyfish",
                    "activities-paddleboard", "dive-briefing"],
    },
    "anne-bonny": {
        "crew": "10",
        "destination": L("Komodo, Raja Ampat & Spice Islands", "Komodo, Raja Ampat & Kepulauan Rempah"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Anne Bonny is a 30-metre Phinisi yacht, hand-built in Sulawesi in 2015 and fully renovated in 2022, "
            "designed for intimate voyages across Indonesia. Perfect for families, couples and small groups, she "
            "offers three en-suite, air-conditioned cabins for up to 9 guests, open-air dining under the stars, "
            "movie nights with a projector and sound system, and relaxed beach setups — cared for by a crew of "
            "10, available exclusively for private charter.",
            "Anne Bonny adalah kapal Phinisi sepanjang 30 meter, dibangun tangan di Sulawesi pada tahun 2015 dan "
            "direnovasi penuh pada tahun 2022, dirancang untuk perjalanan yang intim menjelajahi Indonesia. Cocok "
            "untuk keluarga, pasangan, dan kelompok kecil, Anne Bonny menawarkan tiga kabin en-suite ber-AC untuk "
            "hingga 9 tamu, makan malam di bawah bintang, movie night dengan proyektor dan sound system, serta "
            "beach setup yang santai — dirawat oleh kru berjumlah 10 orang, tersedia eksklusif untuk private "
            "charter."),
        "facilities_short": L(
            "World-class diving with Nitrox, a dedicated dive station, camera station and two tenders, plus "
            "kayaks, stand-up paddleboards, wakeboarding, inland excursions and beach setups. Open-air dining, "
            "a projector and sound system for movie nights, high-speed Starlink Wi-Fi, charging stations "
            "throughout, and a relaxed lounge and sun deck.",
            "Diving kelas dunia dengan Nitrox, dive station dan camera station khusus, serta dua tender, "
            "ditambah kayak, stand-up paddleboard, wakeboard, ekskursi darat, dan beach setup. Ruang makan "
            "outdoor, proyektor dan sound system untuk movie night, Wi-Fi Starlink berkecepatan tinggi, charging "
            "station di berbagai titik, serta lounge dan sun deck yang santai."),
        "cabins": [
            {"photos": ["master-cabin", "master-cabin-2", "bathroom"],
             "name": L("Master Cabin", "Kabin Master"), "count": 1,
             "features": [L("King Bed + 2 Bunk Beds", "Ranjang King + 2 Ranjang Bunk"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
            {"photos": ["double-cabin-2", "double-cabin-3", "double-cabins", "bathroom-2"],
             "name": L("Family Cabin", "Kabin Family"), "count": 2,
             "features": [L("King Bed + 1 Bunk Bed", "Ranjang King + 1 Ranjang Bunk"),
                          L("Private Bathroom", "Kamar Mandi Pribadi"), L("Air-Conditioned", "Dilengkapi AC")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Luxury Phinisi Yacht", "Kapal Phinisi Mewah")),
            (L("Dimension", "Dimensi"), "30 m x 5.7 m"),
            (L("Engine", "Mesin"), "Yanmar 260 HP"),
            (L("Cruising Speed", "Kecepatan Jelajah"), "8 Knots"),
            (L("Crew", "Kru"), "10"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter Only", "Hanya Private Charter")),
        ],
        "seasons": [
            (L("2026", "2026"), "Komodo", "USD 4,450", None),
            (L("2026", "2026"), L("Raja Ampat", "Raja Ampat"), "USD 4,650", None),
            (L("2027", "2027"), "Komodo", "USD 4,700", None),
            (L("2027", "2027"), L("Raja Ampat", "Raja Ampat"), "USD 4,650", None),
            (L("2028", "2028"), "Komodo", "USD 4,900", None),
            (L("2028", "2028"), L("Raja Ampat", "Raja Ampat"), "USD 5,100", None),
        ],
        "faq": [
            (L("What is Anne Bonny?", "Apa itu Anne Bonny?"),
             L("Anne Bonny is a 30-metre Phinisi yacht, hand-built in Sulawesi and fully renovated in 2022. "
               "Designed for intimate voyages, she combines traditional Indonesian craftsmanship with warm, "
               "comfortable interiors and relaxed outdoor spaces.",
               "Anne Bonny adalah kapal Phinisi sepanjang 30 meter, dibangun tangan di Sulawesi dan direnovasi "
               "penuh pada tahun 2022. Dirancang untuk perjalanan yang intim, Anne Bonny memadukan kerajinan "
               "tradisional Indonesia dengan interior yang hangat dan nyaman serta ruang luar yang santai.")),
            (L("How many guests can Anne Bonny accommodate?", "Berapa jumlah tamu yang dapat ditampung Anne Bonny?"),
             L("Anne Bonny welcomes up to 9 guests across three en-suite, air-conditioned cabins.",
               "Anne Bonny menampung hingga 9 tamu di tiga kabin en-suite yang ber-AC.")),
            (L("What is the cabin configuration?", "Bagaimana konfigurasi kabinnya?"),
             L("Anne Bonny features one Master Cabin and two Family Cabins. All three cabins have en-suite "
               "bathrooms, air conditioning and comfortable sleeping arrangements. The Master Cabin features a "
               "king-size bed and two additional bunk beds, while each Family Cabin features a king-size bed and "
               "one additional bunk bed.",
               "Anne Bonny memiliki satu Kabin Master dan dua Kabin Family. Ketiga kabin dilengkapi kamar mandi "
               "en-suite, AC, dan tempat tidur yang nyaman. Kabin Master memiliki ranjang king berukuran besar "
               "dan dua ranjang bunk tambahan, sementara setiap Kabin Family memiliki ranjang king dan satu "
               "ranjang bunk tambahan.")),
            (L("Is Anne Bonny suitable for families?", "Apakah Anne Bonny cocok untuk keluarga?"),
             L("Yes. Anne Bonny is particularly well suited to families, couples and small groups looking for a "
               "more intimate way to explore Indonesia.",
               "Ya. Anne Bonny sangat cocok untuk keluarga, pasangan, dan kelompok kecil yang mencari cara yang "
               "lebih intim untuk menjelajahi Indonesia.")),
            (L("Is Anne Bonny available for private charter?", "Apakah Anne Bonny tersedia untuk private charter?"),
             L("Yes. Anne Bonny is available exclusively for private charter, giving your group the freedom to "
               "shape the journey around your interests and preferred pace.",
               "Ya. Anne Bonny hanya tersedia untuk private charter, memberi kelompok Anda kebebasan untuk "
               "menyusun perjalanan sesuai minat dan ritme yang Anda inginkan.")),
            (L("How many crew members are onboard?", "Berapa jumlah kru di kapal?"),
             L("A professional crew of 10 is onboard to provide attentive service throughout your journey.",
               "Kru profesional berjumlah 10 orang siap memberikan pelayanan penuh perhatian sepanjang "
               "perjalanan Anda.")),
            (L("What is the atmosphere onboard?", "Bagaimana suasana di kapal?"),
             L("Anne Bonny combines natural woods, soft nautical tones and open communal spaces with a warm, "
               "residential feel. The atmosphere is refined yet unpretentious, designed for relaxed days at sea "
               "and intimate moments together.",
               "Anne Bonny memadukan material kayu alami, nuansa nautikal yang lembut, dan ruang bersama yang "
               "terbuka dengan kesan hangat layaknya rumah. Suasananya elegan namun bersahaja, dirancang untuk "
               "hari-hari santai di laut dan momen intim bersama.")),
            (L("What kind of food is served onboard?", "Makanan seperti apa yang disajikan di kapal?"),
             L("Anne Bonny serves a mix of Asian and international cuisine, with buffet breakfast and lunch, and "
               "an à la carte or three-course dinner. Fresh snacks are also available throughout the day, with "
               "dietary requirements accommodated with advance notice.",
               "Anne Bonny menyajikan perpaduan hidangan Asia dan internasional, dengan sarapan dan makan siang "
               "prasmanan, serta makan malam à la carte atau tiga hidangan. Camilan segar juga tersedia sepanjang "
               "hari, dan kebutuhan diet khusus dapat diakomodasi dengan pemberitahuan sebelumnya.")),
            (L("Can you accommodate dietary requirements?", "Apakah kebutuhan diet khusus dapat diakomodasi?"),
             L("Yes. Dietary requirements can be accommodated with prior notice, so please let us know your "
               "preferences before your voyage.",
               "Ya. Kebutuhan diet khusus dapat diakomodasi dengan pemberitahuan sebelumnya, jadi silakan "
               "sampaikan preferensi Anda sebelum perjalanan dimulai.")),
            (L("Is alcohol available onboard, or do we need to bring our own?",
               "Apakah alkohol tersedia di kapal, atau perlu membawa sendiri?"),
             L("Anne Bonny is fully stocked onboard with wine, beer and spirits/cocktails, so you do not need to "
               "bring your own.",
               "Anne Bonny sudah menyediakan wine, bir, dan spirits/koktail di kapal, jadi Anda tidak perlu "
               "membawa sendiri.")),
            (L("Can we bring our own alcohol onboard?", "Bolehkah kami membawa alkohol sendiri ke kapal?"),
             L("Yes. Guests are welcome to bring their own alcohol within reason, capped at one bottle per guest.",
               "Ya. Tamu diperbolehkan membawa alkohol sendiri dalam batas wajar, maksimal satu botol per tamu.")),
            (L("Is there a corkage fee?", "Apakah ada biaya corkage?"),
             L("No, there is no corkage fee.", "Tidak, tidak ada biaya corkage.")),
            (L("Can we go shopping for alcohol before departure if arriving on departure day?",
               "Bisakah kami berbelanja alkohol sebelum keberangkatan jika tiba pada hari keberangkatan?"),
             L("No. As the yacht is fully stocked, we recommend letting the team know your preferences in "
               "advance.",
               "Tidak bisa. Karena kapal sudah menyediakan stok lengkap, kami menyarankan agar Anda "
               "menyampaikan preferensi kepada tim lebih awal.")),
            (L("Is snorkelling and diving gear available and included in the charter price?",
               "Apakah peralatan snorkeling dan diving tersedia dan termasuk dalam harga charter?"),
             L("Yes. Snorkelling and diving equipment is available onboard and included in the charter price.",
               "Ya. Peralatan snorkeling dan diving tersedia di kapal dan sudah termasuk dalam harga charter.")),
            (L("Do you provide snorkelling masks?", "Apakah disediakan masker snorkeling?"),
             L("Yes. Snorkelling masks are provided free of charge.",
               "Ya. Masker snorkeling disediakan secara gratis.")),
            (L("Is diving suitable for beginners?", "Apakah diving cocok untuk pemula?"),
             L("Yes. Discover Scuba Diving courses are available for beginners, while experienced divers can "
               "enjoy guided diving throughout the voyage.",
               "Ya. Kursus Discover Scuba Diving tersedia untuk pemula, sementara penyelam berpengalaman dapat "
               "menikmati guided diving sepanjang perjalanan.")),
            (L("Is Nitrox available?", "Apakah Nitrox tersedia?"),
             L("Yes. Anne Bonny is equipped for Nitrox diving.", "Ya. Anne Bonny dilengkapi untuk diving Nitrox.")),
            (L("What other water activities are available?", "Aktivitas air apa lagi yang tersedia?"),
             L("Beyond diving and snorkelling, guests can enjoy kayaking, stand-up paddleboarding and tubing, "
               "depending on the itinerary and sea conditions.",
               "Selain diving dan snorkeling, tamu dapat menikmati kayak, stand-up paddleboard, dan tubing, "
               "tergantung itinerary dan kondisi laut.")),
            (L("Are activities and excursions included in the experience?",
               "Apakah aktivitas dan ekskursi termasuk dalam pengalaman di kapal?"),
             L("The crew can arrange a range of experiences throughout the voyage, including diving, "
               "snorkelling, water activities, trekking, local village visits and beach setups. Activities can "
               "be tailored around your group and itinerary.",
               "Kru dapat mengatur berbagai pengalaman sepanjang perjalanan, termasuk diving, snorkeling, "
               "aktivitas air, trekking, kunjungan ke desa lokal, dan beach setup. Aktivitas dapat disesuaikan "
               "dengan kelompok dan itinerary Anda.")),
            (L("Can we go ashore during the voyage?", "Bisakah kami turun ke darat selama perjalanan?"),
             L("Yes. Depending on your itinerary, experiences can include light trekking, local village visits, "
               "beach setups and other land excursions.",
               "Ya. Tergantung itinerary Anda, pengalaman dapat mencakup trekking ringan, kunjungan ke desa "
               "lokal, beach setup, dan ekskursi darat lainnya.")),
            (L("Are towels available onboard?", "Apakah handuk tersedia di kapal?"),
             L("Yes, towels are provided onboard.", "Ya, handuk disediakan di kapal.")),
            (L("Do you have charging points for devices?", "Apakah tersedia stop kontak untuk mengisi daya perangkat?"),
             L("Yes. Charging points are available in every cabin and around the boat.",
               "Ya. Stop kontak tersedia di setiap kabin dan di berbagai titik kapal.")),
            (L("Is Wi-Fi available onboard?", "Apakah Wi-Fi tersedia di kapal?"),
             L("Yes. Anne Bonny is equipped with Starlink Wi-Fi, helping you stay connected while at sea.",
               "Ya. Anne Bonny dilengkapi Wi-Fi Starlink, membantu Anda tetap terhubung selama berada di laut.")),
            (L("Is there air conditioning in the cabins?", "Apakah kabin dilengkapi AC?"),
             L("Yes. All three guest cabins are air-conditioned and have en-suite bathrooms.",
               "Ya. Ketiga kabin tamu dilengkapi AC dan kamar mandi en-suite.")),
            (L("Is housekeeping provided?", "Apakah ada layanan housekeeping?"),
             L("Yes. Daily housekeeping is provided throughout your stay.",
               "Ya. Housekeeping harian disediakan sepanjang masa menginap Anda.")),
            (L("What entertainment is available onboard?", "Hiburan apa yang tersedia di kapal?"),
             L("Guests can enjoy an open-air cinema, entertainment systems and spacious areas for relaxing "
               "together.",
               "Tamu dapat menikmati bioskop terbuka, sistem hiburan, dan area luas untuk bersantai bersama.")),
            (L("Is there a beach BBQ?", "Apakah ada BBQ di pantai?"),
             L("Yes. A beach BBQ can be arranged as part of the voyage, offering a relaxed evening on the shore "
               "with freshly grilled dishes and a bonfire.",
               "Ya. BBQ di pantai dapat diatur sebagai bagian dari perjalanan, menawarkan malam santai di pantai "
               "dengan hidangan panggang segar dan api unggun.")),
            (L("Are park fees included in the trip price?", "Apakah biaya taman nasional termasuk dalam harga trip?"),
             L("Yes. National park fees are included in the trip price.",
               "Ya. Biaya taman nasional sudah termasuk dalam harga trip.")),
            (L("What should we bring with us?", "Apa saja yang perlu kami bawa?"),
             L("We recommend bringing comfortable, lightweight clothing, swimwear, sun protection, personal "
               "toiletries and any personal medications you may need. A light layer is also useful for cooler "
               "evenings or air-conditioned areas.",
               "Kami menyarankan membawa pakaian yang nyaman dan ringan, baju renang, pelindung matahari, "
               "perlengkapan mandi pribadi, dan obat-obatan pribadi yang Anda butuhkan. Pakaian lapis tipis juga "
               "berguna untuk malam yang lebih sejuk atau area ber-AC.")),
            (L("Do we need to bring our own snorkelling equipment?",
               "Apakah kami perlu membawa peralatan snorkeling sendiri?"),
             L("No. Snorkelling equipment is available onboard and included in the charter price.",
               "Tidak perlu. Peralatan snorkeling tersedia di kapal dan sudah termasuk dalam harga charter.")),
            (L("Can we request specific meals or dietary preferences?",
               "Bisakah kami meminta menu atau preferensi diet tertentu?"),
             L("Yes. Please share any dietary requirements or preferences with the team before departure so the "
               "chef can prepare accordingly.",
               "Ya. Silakan sampaikan kebutuhan atau preferensi diet Anda kepada tim sebelum keberangkatan agar "
               "chef dapat menyiapkannya sesuai kebutuhan.")),
            (L("Can the itinerary be tailored to our group?", "Bisakah itinerary disesuaikan dengan kelompok kami?"),
             L("Yes. Anne Bonny offers tailor-made itineraries, allowing activities, excursions and experiences "
               "to be shaped around your group and the destination.",
               "Ya. Anne Bonny menawarkan itinerary yang dapat disesuaikan, sehingga aktivitas, ekskursi, dan "
               "pengalaman dapat disusun sesuai kelompok dan destinasi Anda.")),
            (L("Which destinations can we explore with Anne Bonny?",
               "Destinasi apa saja yang dapat dijelajahi bersama Anne Bonny?"),
             L("Anne Bonny sails through some of Indonesia's most remarkable destinations, including Komodo, "
               "Raja Ampat and the Spice Islands, according to the appropriate sailing season.",
               "Anne Bonny berlayar menjelajahi beberapa destinasi paling menakjubkan di Indonesia, termasuk "
               "Komodo, Raja Ampat, dan Kepulauan Rempah, sesuai dengan musim pelayaran yang tepat.")),
            (L("When is the best time to sail with Anne Bonny?", "Kapan waktu terbaik berlayar bersama Anne Bonny?"),
             L("The ideal season depends on your chosen destination. Komodo, Raja Ampat and the Spice Islands "
               "each have their own seasonal sailing windows, and our team can recommend the most suitable "
               "itinerary for your travel dates.",
               "Musim ideal tergantung pada destinasi yang Anda pilih. Komodo, Raja Ampat, dan Kepulauan Rempah "
               "masing-masing memiliki jendela musim pelayaran tersendiri, dan tim kami dapat merekomendasikan "
               "itinerary yang paling sesuai untuk tanggal perjalanan Anda.")),
            (L("How long can we charter Anne Bonny for?", "Berapa lama kami dapat menyewa Anne Bonny?"),
             L("Private charters can be arranged for different durations depending on the destination and "
               "itinerary. Our team can help tailor the length of your voyage to your plans. The current website "
               "lists private charters from two nights in Komodo and five nights in Raja Ampat.",
               "Private charter dapat diatur dengan durasi yang berbeda tergantung destinasi dan itinerary. Tim "
               "kami dapat membantu menyesuaikan lama perjalanan Anda dengan rencana Anda. Situs web saat ini "
               "mencantumkan private charter mulai dari dua malam di Komodo dan lima malam di Raja Ampat.")),
        ],
        "inclusions": [
            L("Marine park, harbour and community fees", "Biaya taman nasional, pelabuhan, dan komunitas"),
            L("Full board with fusion food, including 3 meals per day, snacks, soft drinks & fresh juices, "
              "coffee and tea",
              "Full board dengan hidangan fusion, termasuk 3 kali makan per hari, camilan, minuman ringan & jus "
              "segar, kopi, dan teh"),
            L("Room and beach towels", "Handuk kamar dan pantai"),
            L("Sustainable toiletries and amenities", "Perlengkapan mandi dan amenities yang berkelanjutan"),
            L("Snorkelling excursions", "Ekskursi snorkeling"),
            L("Shore excursions & island expeditions", "Ekskursi darat & ekspedisi pulau"),
            L("Excursion dives for certified divers", "Dive ekskursi untuk penyelam bersertifikat"),
            L("Snorkelling gear", "Peralatan snorkeling"),
            L("Diving gear", "Peralatan diving"),
            L("Land or sea transfers from/to Airport – Yacht – Airport or hotel if similar distance",
              "Transfer darat atau laut dari/ke Bandara – Kapal – Bandara atau hotel jika jaraknya serupa"),
            L("Starlink internet connection (if available)", "Koneksi internet Starlink (jika tersedia)"),
        ],
        "exclusions": [
            L("International and domestic flights & airport tax if any",
              "Penerbangan internasional dan domestik & pajak bandara jika ada"),
            L("Dive insurance (mandatory for scuba divers)", "Asuransi diving (wajib untuk penyelam scuba)"),
            L("Dive computers, torches and 15L tanks (available for rent onboard)",
              "Dive computer, senter, dan tabung 15L (tersedia untuk disewa di kapal)"),
            L("Nitrox: USD 15 / day / person", "Nitrox: USD 15 / hari / orang"),
            L("Travel insurance (recommended)", "Asuransi perjalanan (disarankan)"),
            L("Alcoholic beverages", "Minuman beralkohol"),
            L("Massages – to be discussed and approved by Anne Bonny",
              "Pijat – perlu didiskusikan dan disetujui oleh Anne Bonny"),
            L("Crew gratuities at your discretion – Indonesian standards 10% of the total amount of the charter",
              "Gratuitas kru sesuai keinginan Anda – standar Indonesia 10% dari total biaya charter"),
            L("Dive courses and certifications – to be discussed and approved by Anne Bonny before the charter "
              "starts",
              "Kursus dan sertifikasi diving – perlu didiskusikan dan disetujui oleh Anne Bonny sebelum charter "
              "dimulai"),
            L("Procurement of goods outside of the standard menus and availabilities, including any special "
              "foods (e.g. special diet food, special wines and spirits)",
              "Pengadaan barang di luar menu dan ketersediaan standar, termasuk makanan khusus (misalnya makanan "
              "diet khusus, wine dan spirits khusus)"),
            L("Anything not listed in the Inclusions mentioned above",
              "Hal lain yang tidak tercantum dalam Termasuk di atas"),
        ],
        "gallery": ["sailing", "friends", "deck", "dining-hammocks", "lounge-view", "hammock-view", "view",
                    "speedboat", "movie-night", "beach-02", "beach-03", "rain", "dive-seahorse"],
    },
    "the-oracle": {
        "crew": "10",
        "destination": L("Komodo National Park & Raja Ampat", "Taman Nasional Komodo & Raja Ampat"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "The Oracle is a custom-built 35-metre Phinisi yacht launched in 2019 and carefully designed by her "
            "Blue Karma hotelier owners, evoking Indonesian heritage through locally sourced wood and traditional "
            "boatbuilding methods. Suited for a maximum of 6 guests across three en-suite, air-conditioned cabins "
            "and cared for by a crew of 10, she is available exclusively for private charter — an intimate choice "
            "for families, couples or a close group of friends.",
            "The Oracle adalah kapal Phinisi custom sepanjang 35 meter yang diluncurkan pada tahun 2019 dan "
            "dirancang dengan cermat oleh pemiliknya yang juga hotelier Blue Karma, menghadirkan warisan Indonesia "
            "lewat kayu yang bersumber lokal dan metode pembuatan kapal tradisional. Cocok untuk maksimal 6 tamu "
            "di tiga kabin en-suite ber-AC, dirawat oleh kru berjumlah 10 orang, dan tersedia eksklusif untuk "
            "private charter — pilihan yang intim untuk keluarga, pasangan, atau kelompok kecil teman."),
        "facilities_short": L(
            "An indoor lounge with entertainment system, spacious outdoor decks with sunbeds, indoor and alfresco "
            "dining spaces, panoramic ocean-view windows, an onboard projector and sound system, spa and massage "
            "services, a 6-metre speedboat for transfers and excursions, and a full range of water sports "
            "equipment — diving, snorkelling, kayaking and paddleboarding — plus Wi-Fi when in range.",
            "Lounge indoor dengan sistem hiburan, dek outdoor yang luas dengan sunbed, ruang makan indoor dan "
            "alfresco, jendela panorama menghadap laut, proyektor dan sound system di kapal, layanan spa dan "
            "pijat, speedboat 6 meter untuk transfer dan ekskursi, serta peralatan olahraga air lengkap — diving, "
            "snorkeling, kayak, dan paddleboard — ditambah Wi-Fi ketika berada dalam jangkauan."),
        "cabins": [
            {"photos": ["luxe-bed", "luxe-shower"],
             "name": L("Luxe Cabin", "Kabin Luxe"), "count": 1,
             "features": [L("King Bed with Premium Swiss Bedding", "Ranjang King dengan Linen Swiss Premium"),
                          L("Private En-Suite Bathroom", "Kamar Mandi En-Suite Pribadi"),
                          L("Air-Conditioned", "Dilengkapi AC"),
                          L("Eco-Friendly Amenities", "Amenities Ramah Lingkungan")]},
            {"photos": ["master-bed", "master-bath-1", "master-bath-2"],
             "name": L("Master Cabin", "Kabin Master"), "count": 2,
             "features": [L("King Bed with Premium Latex Mattress", "Ranjang King dengan Kasur Latex Premium"),
                          L("Private En-Suite Bathroom", "Kamar Mandi En-Suite Pribadi"),
                          L("Air-Conditioned", "Dilengkapi AC"),
                          L("Eco-Friendly Amenities", "Amenities Ramah Lingkungan")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Luxury Phinisi Yacht", "Kapal Phinisi Mewah")),
            (L("Dimension", "Dimensi"), "35 m x 7.5 m"),
            (L("Draft", "Draft"), "3.5 m"),
            (L("Engine", "Mesin"), "Yuchai 420 HP"),
            (L("Cruising Speed", "Kecepatan Jelajah"), "12 Knots"),
            (L("Crew", "Kru"), "10"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter Only", "Hanya Private Charter")),
        ],
        "seasons": [
            (L("Komodo", "Komodo"), "", "USD 6,250", None),
            (L("Raja Ampat & Other Destinations", "Raja Ampat & Destinasi Lainnya"), "", "USD 6,850", None),
            (L("2027", "2027"), "Komodo", "USD 6,250", 3),
            (L("2027", "2027"), L("Raja Ampat & Other Destinations", "Raja Ampat & Destinasi Lainnya"), "USD 6,850", 5),
        ],
        "vat_percent": 11,
        "faq": [
            (L("What is The Oracle?", "Apa itu The Oracle?"),
             L("The Oracle is a custom-built 35-metre Phinisi yacht launched in 2019 by her Blue Karma hotelier "
               "owners, blending traditional Indonesian boatbuilding with a refined, sustainable design "
               "philosophy.",
               "The Oracle adalah kapal Phinisi custom sepanjang 35 meter yang diluncurkan pada tahun 2019 oleh "
               "pemiliknya yang juga hotelier Blue Karma, memadukan pembuatan kapal tradisional Indonesia dengan "
               "filosofi desain yang elegan dan berkelanjutan.")),
            (L("How many guests can The Oracle accommodate?", "Berapa jumlah tamu yang dapat ditampung The Oracle?"),
             L("The Oracle welcomes up to 6 guests across three en-suite, air-conditioned cabins — 2 Master "
               "Cabins and 1 Luxe Cabin.",
               "The Oracle menampung hingga 6 tamu di tiga kabin en-suite yang ber-AC — 2 Kabin Master dan 1 "
               "Kabin Luxe.")),
            (L("What is the cabin configuration?", "Bagaimana konfigurasi kabinnya?"),
             L("The Oracle features 2 Master Cabins with king-size beds on premium latex mattresses, and 1 Luxe "
               "Cabin with a king-size bed and premium Swiss bedding. All three cabins have private en-suite "
               "bathrooms, air conditioning and eco-friendly amenities.",
               "The Oracle memiliki 2 Kabin Master dengan ranjang king berkasur latex premium, dan 1 Kabin Luxe "
               "dengan ranjang king berlinen Swiss premium. Ketiga kabin memiliki kamar mandi en-suite pribadi, "
               "AC, dan amenities ramah lingkungan.")),
            (L("Who is The Oracle best suited for?", "The Oracle paling cocok untuk siapa?"),
             L("The Oracle is ideal for families, couples and close groups of friends seeking a private and "
               "refined space at sea.",
               "The Oracle ideal untuk keluarga, pasangan, dan kelompok kecil teman yang mencari ruang pribadi "
               "dan elegan di laut.")),
            (L("Is The Oracle available for shared trips?", "Apakah The Oracle tersedia untuk perjalanan berbagi (shared trip)?"),
             L("No. The Oracle is available only for private charter.",
               "Tidak. The Oracle hanya tersedia untuk private charter.")),
            (L("Which destinations does The Oracle visit?", "Destinasi apa saja yang disinggahi The Oracle?"),
             L("The Oracle cruises Komodo National Park and Raja Ampat.",
               "The Oracle berlayar ke Taman Nasional Komodo dan Raja Ampat.")),
            (L("How many crew members are onboard?", "Berapa jumlah kru di kapal?"),
             L("A professional crew of 10 is onboard, including a Cruise Director, Captain, Executive Chef, Spa "
               "Therapist, Service Crew and Engineers.",
               "Kru profesional berjumlah 10 orang berada di kapal, termasuk Cruise Director, Kapten, Executive "
               "Chef, Terapis Spa, Service Crew, dan Engineer.")),
            (L("What water activities are available?", "Aktivitas air apa saja yang tersedia?"),
             L("Guests can enjoy scuba diving (for certified divers), snorkelling, stand-up paddleboarding and "
               "sea kayaking, plus speedboat rides, using The Oracle's 6-metre, 150 HP speedboat.",
               "Tamu dapat menikmati scuba diving (untuk penyelam bersertifikat), snorkeling, stand-up "
               "paddleboard, dan sea kayak, serta speedboat rides, menggunakan speedboat The Oracle berukuran 6 "
               "meter dan 150 HP.")),
            (L("Is massage or spa treatment available?", "Apakah perawatan pijat atau spa tersedia?"),
             L("Yes. Up to two massage sessions per day can be proposed by the onboard spa therapist.",
               "Ya. Hingga dua sesi pijat per hari dapat diusulkan oleh terapis spa di kapal.")),
            (L("Is Wi-Fi available onboard?", "Apakah Wi-Fi tersedia di kapal?"),
             L("Yes, Wi-Fi is available when in range.", "Ya, Wi-Fi tersedia ketika berada dalam jangkauan.")),
            (L("Are national park fees included?", "Apakah biaya taman nasional termasuk?"),
             L("Yes. National park fees are included in the charter price.",
               "Ya. Biaya taman nasional sudah termasuk dalam harga charter.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "inclusions": [
            L("Luxury accommodation for 4–6 guests", "Akomodasi mewah untuk 4–6 tamu"),
            L("All gourmet meals, refreshments and non-alcoholic beverages",
              "Semua hidangan gourmet, refreshment, dan minuman non-alkohol"),
            L("Land transfers to and from port", "Transfer darat dari dan ke pelabuhan"),
            L("National Park fees", "Biaya Taman Nasional"),
            (L("Professional crew of 10", "Kru profesional berjumlah 10 orang"),
             [L("Cruise Director", "Cruise Director"), L("Captain", "Kapten"), L("Executive Chef", "Executive Chef"),
              L("Spa Therapist", "Terapis Spa"), L("Service Crew", "Service Crew"), L("Engineers", "Engineer")]),
            L("Activities and use of all water sports equipment, including scuba diving, snorkelling, stand-up "
              "paddleboards, sea kayaks and speedboat rides",
              "Aktivitas dan penggunaan seluruh peralatan olahraga air, termasuk scuba diving, snorkeling, "
              "stand-up paddleboard, sea kayak, dan speedboat rides"),
            L("All land excursions, including community visits, national park tours, trekking, island hopping "
              "and beach picnic setups",
              "Semua ekskursi darat, termasuk kunjungan komunitas, tur taman nasional, trekking, island hopping, "
              "dan beach picnic setup"),
            L("Diving for certified divers", "Diving untuk penyelam bersertifikat"),
            L("Massage treatment (up to 2 per day, proposed by the therapist)",
              "Perawatan pijat (hingga 2 kali per hari, diusulkan oleh terapis)"),
        ],
        "exclusions": [
            L("Alcoholic beverages", "Minuman beralkohol"),
            L("PADI dive certification courses", "Kursus sertifikasi diving PADI"),
            L("Travel and dive insurance", "Asuransi perjalanan dan diving"),
            L("Repositioning fees, where applicable (one-way trips or trips starting away from the seasonal home "
              "port)",
              "Biaya repositioning, bila berlaku (trip satu arah atau trip yang dimulai jauh dari home port "
              "musiman)"),
            L("Crew gratuities", "Gratuitas kru"),
            L("Anything not listed in the Inclusions mentioned above",
              "Hal lain yang tidak tercantum dalam Termasuk di atas"),
        ],
        "gallery": ["aerial-vessel", "exterior-deck", "lounge-bar", "dining-aerial", "dining-closeup", "family",
                    "yoga", "wakeboard", "kayaking", "massage"],
    },
    "jinggo-janggo": {
        "crew": "5",
        "destination": L("Komodo National Park", "Taman Nasional Komodo"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Jinggo Janggo is a traditional 22-metre Phinisi, built in Sulawesi and designed as a private "
            "sanctuary at sea. Sailing from Labuan Bajo into Komodo National Park, she blends the timeless "
            "character of a traditional Indonesian Phinisi with light, contemporary interiors. With 2 cozy "
            "private cabins sharing an air-conditioned bathroom, a crew of 5 and a maximum of 5 guests, she "
            "is available exclusively for private charter — ideal for couples, families or close groups of "
            "friends seeking an intimate, relaxed escape.",
            "Jinggo Janggo adalah kapal Phinisi tradisional sepanjang 22 meter, dibangun di Sulawesi dan "
            "dirancang sebagai sanctuary pribadi di laut. Berlayar dari Labuan Bajo menuju Taman Nasional "
            "Komodo, ia memadukan karakter khas Phinisi tradisional Indonesia dengan interior yang ringan dan "
            "kontemporer. Dengan 2 kabin pribadi yang nyaman berbagi kamar mandi ber-AC, kru berjumlah 5 "
            "orang, dan maksimal 5 tamu, kapal ini tersedia eksklusif untuk private charter — pilihan ideal "
            "untuk pasangan, keluarga, atau kelompok kecil teman yang mencari pelarian yang intim dan santai."),
        "facilities_short": L(
            "A private chef, indoor lounge and dining area, and a cozy, fully shaded sun deck perfect for "
            "relaxing and alfresco dining. Activities include diving with skilled dive-master supervision, "
            "snorkelling with equipment provided, paddleboarding, trekking and island hopping.",
            "Private chef, lounge indoor dan ruang makan, serta sun deck yang nyaman dan teduh penuh, cocok "
            "untuk bersantai dan makan alfresco. Aktivitas meliputi diving dengan pengawasan dive-master yang "
            "terampil, snorkeling dengan peralatan disediakan, paddleboard, trekking, dan island hopping."),
        "cabins": [
            {"photos": ["cabin1-lounge", "cabin1-doorway", "cabin1-bed", "bathroom"],
             "name": L("Cabin 1", "Kabin 1"), "count": 1,
             "features": [L("Double Bed", "Ranjang Double"),
                          L("Bedside Organizer", "Organizer Samping Ranjang"),
                          L("Air-Conditioned", "Dilengkapi AC"),
                          L("Shared Bathroom", "Kamar Mandi Berbagi")]},
            {"photos": ["cabin2-hats", "cabin2-table", "cabin2-family", "bathroom"],
             "name": L("Cabin 2", "Kabin 2"), "count": 1,
             "features": [L("Double Bed with Additional Single Bed", "Ranjang Double dengan Ranjang Single Tambahan"),
                          L("Bedside Organizer", "Organizer Samping Ranjang"),
                          L("Air-Conditioned", "Dilengkapi AC"),
                          L("Shared Bathroom", "Kamar Mandi Berbagi")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Phinisi Yacht", "Kapal Phinisi")),
            (L("Dimension", "Dimensi"), "22 m x 4.5 m"),
            (L("Draft", "Draft"), "1.8 m"),
            (L("Engine", "Mesin"), "Mitsubishi Diesel 75 HP"),
            (L("Cruising Speed", "Kecepatan Jelajah"), "5-6 Knots"),
            (L("Crew", "Kru"), "5"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter Only", "Hanya Private Charter")),
        ],
        "seasons": [
            (L("Off-Peak Season", "Musim Rendah"), "", "USD 1,750", None),
            (L("Peak Season", "Musim Puncak"), "", "USD 1,950", None),
        ],
        "faq": [
            (L("What is Jinggo Janggo?", "Apa itu Jinggo Janggo?"),
             L("Jinggo Janggo is a traditional 22-metre Phinisi yacht, built in Sulawesi and designed as a "
               "close-knit private sanctuary at sea, blending traditional Indonesian boatbuilding with light, "
               "contemporary interiors.",
               "Jinggo Janggo adalah kapal Phinisi tradisional sepanjang 22 meter, dibangun di Sulawesi dan "
               "dirancang sebagai sanctuary pribadi di laut yang hangat, memadukan pembuatan kapal tradisional "
               "Indonesia dengan interior yang ringan dan kontemporer.")),
            (L("How many guests can Jinggo Janggo accommodate?", "Berapa jumlah tamu yang dapat ditampung Jinggo Janggo?"),
             L("Jinggo Janggo welcomes up to 5 guests across 2 cozy, air-conditioned double cabins with a "
               "shared bathroom.",
               "Jinggo Janggo menampung hingga 5 tamu di 2 kabin double yang nyaman dan ber-AC dengan kamar "
               "mandi berbagi.")),
            (L("What is the cabin configuration?", "Bagaimana konfigurasi kabinnya?"),
             L("Jinggo Janggo features 2 double cabins with a shared bathroom, bedside organizers and air "
               "conditioning. One cabin also has an additional single bed.",
               "Jinggo Janggo memiliki 2 kabin double dengan kamar mandi berbagi, organizer samping ranjang, "
               "dan AC. Salah satu kabin juga memiliki ranjang single tambahan.")),
            (L("Who is Jinggo Janggo best suited for?", "Jinggo Janggo paling cocok untuk siapa?"),
             L("Jinggo Janggo is ideal for couples seeking an intimate escape, families, and friends "
               "travelling together who want a close-knit, comfortable charter at excellent value.",
               "Jinggo Janggo ideal untuk pasangan yang mencari pelarian yang intim, keluarga, dan teman yang "
               "bepergian bersama yang menginginkan charter yang hangat, nyaman, dan bernilai sangat baik.")),
            (L("Is Jinggo Janggo available for shared trips?", "Apakah Jinggo Janggo tersedia untuk perjalanan berbagi (shared trip)?"),
             L("No. Jinggo Janggo is available only for private charter.",
               "Tidak. Jinggo Janggo hanya tersedia untuk private charter.")),
            (L("Which destinations does Jinggo Janggo visit?", "Destinasi apa saja yang disinggahi Jinggo Janggo?"),
             L("Jinggo Janggo cruises Komodo National Park and its surrounding islands.",
               "Jinggo Janggo berlayar ke Taman Nasional Komodo dan pulau-pulau sekitarnya.")),
            (L("How many crew members are onboard?", "Berapa jumlah kru di kapal?"),
             L("A crew of 5 is onboard, including an English-speaking cruise director.",
               "Kru berjumlah 5 orang berada di kapal, termasuk cruise director yang berbahasa Inggris.")),
            (L("What water activities are available?", "Aktivitas air apa saja yang tersedia?"),
             L("Guests can enjoy diving with skilled dive-master supervision, snorkelling with equipment "
               "provided, and paddleboarding.",
               "Tamu dapat menikmati diving dengan pengawasan dive-master yang terampil, snorkeling dengan "
               "peralatan disediakan, dan paddleboard.")),
            (L("Are diving and snorkelling equipment included?", "Apakah peralatan diving dan snorkeling termasuk?"),
             L("Snorkelling equipment is included. Diving is available at USD 165 per diver, plus diving "
               "equipment at USD 30 per person per day.",
               "Peralatan snorkeling sudah termasuk. Diving tersedia dengan biaya USD 165 per penyelam, "
               "ditambah peralatan diving USD 30 per orang per hari.")),
            (L("Are national park fees included?", "Apakah biaya taman nasional termasuk?"),
             L("No. Komodo National Park fees are USD 25 per person per day, payable separately.",
               "Tidak. Biaya Taman Nasional Komodo sebesar USD 25 per orang per hari, dibayar terpisah.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "inclusions": [
            L("Three meals per day plus all-day snacks", "Tiga kali makan per hari ditambah snack sepanjang hari"),
            L("Soft drinks", "Minuman ringan"),
            L("Private boat", "Kapal pribadi"),
            L("Return airport transfers", "Transfer bandara pulang-pergi"),
            L("English-speaking cruise director", "Cruise director berbahasa Inggris"),
            L("Snorkelling equipment", "Peralatan snorkeling"),
            L("Professional crew", "Kru profesional"),
        ],
        "exclusions": [
            L("Diving package: USD 165 per diver", "Paket diving: USD 165 per penyelam"),
            L("Diving equipment: USD 30 per person per day", "Peralatan diving: USD 30 per orang per hari"),
            L("National park fees & land excursions — Komodo National Park: USD 25 per person per day",
              "Biaya taman nasional & ekskursi darat — Taman Nasional Komodo: USD 25 per orang per hari"),
            L("Alcoholic beverages", "Minuman beralkohol"),
            L("Gratuities for the crew", "Gratuitas untuk kru"),
            L("Diving certification", "Sertifikasi diving"),
            L("Dive computer: USD 10 per day (not included in the diving equipment package)",
              "Dive computer: USD 10 per hari (tidak termasuk dalam paket peralatan diving)"),
            L("Dive torch: USD 5 per day (not included in the diving equipment package)",
              "Dive torch: USD 5 per hari (tidak termasuk dalam paket peralatan diving)"),
        ],
        "gallery": ["vessel-paddleboard", "aerial-deck-yoga", "bow-lounge-wine", "bow-lounge", "bow-sunset",
                    "family", "dining-spread", "galley"],
    },
    "mutiara-laut": {
        "crew": "16-18",
        "destination": L("Komodo, Raja Ampat & Spice Islands", "Komodo, Raja Ampat & Kepulauan Rempah"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Mutiara Laut — \"Pearl of the Sea\" — is a 46-metre classic schooner yacht built in 2009, blending "
            "the elegance of an 18th-century North Atlantic schooner with the heritage of Sulawesi's legendary "
            "phinisi craftsmanship. Fully refitted in 2023, she carries up to 15 guests across seven thoughtfully "
            "designed cabins, cared for by a crew of 16 to 18, and is available for exclusive private charter or "
            "a shared cabin voyage — a graceful way to explore the Indonesian archipelago under full sail.",
            "Mutiara Laut — \"Mutiara dari Laut\" — adalah kapal schooner klasik sepanjang 46 meter yang dibangun "
            "pada tahun 2009, memadukan keanggunan schooner North Atlantic abad ke-18 dengan warisan pengerjaan "
            "phinisi legendaris dari Sulawesi. Telah direfit penuh pada tahun 2023, kapal ini menampung hingga 15 "
            "tamu di tujuh kabin yang dirancang dengan cermat, dirawat oleh kru berjumlah 16 hingga 18 orang, dan "
            "tersedia untuk private charter eksklusif maupun shared cabin voyage — cara yang anggun untuk "
            "menjelajahi kepulauan Indonesia dengan layar penuh."),
        "facilities_short": L(
            "Spacious indoor and outdoor lounges, dining areas on deck and in the saloon, and wide teak decks for "
            "sunbathing or stargazing. Onboard extras include a dive compressor and Nitrox blender, a 6-metre RIB "
            "tender, Wi-Fi and Starlink, an espresso machine, ice maker and movie projector, yoga mats, and "
            "professional massage service — alongside a full range of water toys: diving, snorkelling, "
            "kayaking, paddleboarding, waterskiing and wakeboarding.",
            "Lounge indoor dan outdoor yang luas, area makan di dek dan di saloon, serta dek teak yang lega untuk "
            "berjemur atau menikmati bintang malam. Fasilitas tambahan meliputi dive compressor dan Nitrox "
            "blender, tender RIB 6 meter, Wi-Fi dan Starlink, mesin espresso, ice maker dan movie projector, "
            "yoga mat, serta layanan pijat profesional — ditambah peralatan olahraga air lengkap: diving, "
            "snorkeling, kayak, paddleboard, waterski, dan wakeboard."),
        "cabins": [
            {"photos": ["cabin-master-suite", "cabin-master-bed", "cabin-master-closeup", "cabin-bathroom"],
             "name": L("Master Cabin", "Kabin Master"), "count": 1,
             "features": [L("King Size Bed", "Ranjang King"),
                          L("Main Deck", "Dek Utama"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Private Terrace", "Teras Pribadi"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-double-bed", "cabin-double-twin", "cabin-double-twin2"],
             "name": L("Double Cabins", "Kabin Double"), "count": 4,
             "features": [L("King Size Bed, Convertible to Twin Beds", "Ranjang King, Dapat Diubah Menjadi Twin"),
                          L("Lower Deck", "Dek Bawah"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-front-queen", "cabin-front-elegant", "cabin-front-desk"],
             "name": L("Front Cabins", "Kabin Depan"), "count": 2,
             "features": [L("Queen Size Bed", "Ranjang Queen"),
                          L("Lower Deck", "Dek Bawah"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Classic Schooner Sailing Yacht", "Kapal Layar Schooner Klasik")),
            (L("Dimension", "Dimensi"), "46 m x 9.4 m"),
            (L("Draft", "Draft"), "3.1 m"),
            (L("Engine", "Mesin"), "Yanmar 6AY-ET"),
            (L("Cruising Speed", "Kecepatan Jelajah"), "9 Knots"),
            (L("Crew", "Kru"), "16-18"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter or Shared Voyage", "Private Charter atau Shared Voyage")),
        ],
        "seasons": [
            (L("Private Charter", "Private Charter"), L("Whole Yacht", "Seluruh Kapal"), "USD 14,500", None),
        ],
        "shared_cabins": [
            (L("Master Cabin (per person)", "Kabin Master (per orang)"), "USD 1,750"),
            (L("Double Cabin (per person)", "Kabin Double (per orang)"), "USD 1,150"),
            (L("Front Cabin (per person)", "Kabin Depan (per orang)"), "USD 950"),
        ],
        "vat_percent": 11,
        "faq": [
            (L("What type of yacht is Mutiara Laut?", "Apa jenis kapal Mutiara Laut?"),
             L("Mutiara Laut is a 46-metre classic wooden schooner yacht inspired by an 18th-century North "
               "Atlantic schooner, built in 2009 and thoughtfully refitted in 2023 with modern comfort and "
               "Indonesian craftsmanship.",
               "Mutiara Laut adalah kapal schooner kayu klasik sepanjang 46 meter yang terinspirasi dari "
               "schooner North Atlantic abad ke-18, dibangun pada tahun 2009 dan direfit dengan cermat pada "
               "2023 dengan kenyamanan modern dan pengerjaan khas Indonesia.")),
            (L("How many guests can Mutiara Laut accommodate?", "Berapa jumlah tamu yang dapat ditampung Mutiara Laut?"),
             L("Mutiara Laut welcomes up to 15 guests across 7 cabins — 1 Master Cabin, 4 Double Cabins and 2 "
               "Front Cabins.",
               "Mutiara Laut menampung hingga 15 tamu di 7 kabin — 1 Kabin Master, 4 Kabin Double, dan 2 Kabin "
               "Depan.")),
            (L("What is the cabin configuration?", "Bagaimana konfigurasi kabinnya?"),
             L("The Master Cabin has a king bed, private terrace and en-suite bathroom on the main deck. The "
               "Double Cabins have king beds convertible to twin beds, and the Front Cabins have queen beds — "
               "both on the lower deck with en-suite bathrooms and air conditioning.",
               "Kabin Master memiliki ranjang king, teras pribadi, dan kamar mandi en-suite di dek utama. Kabin "
               "Double memiliki ranjang king yang dapat diubah menjadi twin, dan Kabin Depan memiliki ranjang "
               "queen — keduanya di dek bawah dengan kamar mandi en-suite dan AC.")),
            (L("Is Mutiara Laut available for private charter or shared voyages?", "Apakah Mutiara Laut tersedia untuk private charter atau shared voyage?"),
             L("Both. Mutiara Laut can be chartered exclusively as a whole yacht, or booked by the cabin on a "
               "shared voyage.",
               "Keduanya. Mutiara Laut dapat dicarter secara eksklusif sebagai satu kapal penuh, atau dipesan "
               "per kabin pada shared voyage.")),
            (L("How fast and stable is the yacht under sail?", "Seberapa cepat dan stabil kapal ini saat berlayar?"),
             L("With her seven-sail configuration, Mutiara Laut cruises gracefully at 8 to 10 knots under "
               "favorable wind, offering a calm and steady ride even on longer crossings.",
               "Dengan konfigurasi tujuh layarnya, Mutiara Laut melaju dengan anggun pada kecepatan 8 hingga 10 "
               "knot saat angin mendukung, memberikan perjalanan yang tenang dan stabil bahkan pada pelayaran "
               "jarak jauh.")),
            (L("What activities and water toys are available on board?", "Aktivitas dan water toys apa saja yang tersedia di kapal?"),
             L("Activities include snorkelling, diving, kayaking, paddleboarding, waterskiing, wakeboarding, "
               "beach setups, cultural visits, trekking and birdwatching.",
               "Aktivitas meliputi snorkeling, diving, kayak, paddleboard, waterski, wakeboard, beach setup, "
               "kunjungan budaya, trekking, dan birdwatching.")),
            (L("Are food, drinks and crew services included in the charter price?", "Apakah makanan, minuman, dan layanan kru termasuk dalam harga charter?"),
             L("Yes — all meals, non-alcoholic beverages, daily activities and crew services are included. "
               "Alcoholic beverages and crew gratuities are not included.",
               "Ya — semua hidangan, minuman non-alkohol, aktivitas harian, dan layanan kru sudah termasuk. "
               "Minuman beralkohol dan gratuitas kru tidak termasuk.")),
            (L("Is Wi-Fi available on board?", "Apakah Wi-Fi tersedia di kapal?"),
             L("Yes, Wi-Fi and Starlink are available onboard, though connection strength may vary depending on "
               "location.",
               "Ya, Wi-Fi dan Starlink tersedia di kapal, meskipun kekuatan sinyal dapat bervariasi tergantung "
               "lokasi.")),
            (L("Are massages available on board?", "Apakah layanan pijat tersedia di kapal?"),
             L("Yes, guests can enjoy professional onboard massage services, including private beach massages "
               "on selected itineraries.",
               "Ya, tamu dapat menikmati layanan pijat profesional di kapal, termasuk pijat pantai pribadi pada "
               "itinerary tertentu.")),
            (L("Which destinations does Mutiara Laut visit?", "Destinasi apa saja yang disinggahi Mutiara Laut?"),
             L("Mutiara Laut sails to Raja Ampat (November–April), Komodo National Park (April–September) and "
               "the Spice Islands (April–May and October–November), alongside tailor-made signature expeditions.",
               "Mutiara Laut berlayar ke Raja Ampat (November–April), Taman Nasional Komodo (April–September), "
               "dan Kepulauan Rempah (April–Mei dan Oktober–November), serta ekspedisi signature yang "
               "disesuaikan.")),
            (L("How many crew members are onboard?", "Berapa jumlah kru di kapal?"),
             L("A professional crew of 16 to 18 is onboard, including an experienced Cruise Director.",
               "Kru profesional berjumlah 16 hingga 18 orang berada di kapal, termasuk Cruise Director yang "
               "berpengalaman.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "inclusions_private": [
            L("Private cabin or private boat", "Kabin pribadi atau kapal pribadi"),
            L("Local transfers to/from airport to port", "Transfer lokal dari/ke bandara menuju pelabuhan"),
            L("Full board, freshly cooked meals & snacks", "Full board, makanan segar yang dimasak langsung & snack"),
            L("Soft drinks, tea, coffee, espresso & local beer",
              "Minuman ringan, teh, kopi, espresso & bir lokal"),
            L("Snorkeling & diving gear, 2 double kayaks, 4 double stand up paddles, volleyball beach ball, "
              "card games, yoga mats, etc.",
              "Peralatan snorkeling & diving, 2 kayak ganda, 4 papan stand up paddle ganda, bola voli pantai, "
              "permainan kartu, yoga mat, dll."),
            L("Indonesian / English speaking expedition leader",
              "Pemandu ekspedisi berbahasa Indonesia / Inggris"),
            L("National Park fees, all land excursions on the schedule and guide fee",
              "Biaya Taman Nasional, semua ekskursi darat sesuai jadwal dan biaya pemandu"),
            L("Nitrox for certified divers", "Nitrox untuk penyelam bersertifikat"),
            L("Dive master's and snorkeling guides", "Dive master dan pemandu snorkeling"),
            L("3 sessions of 1-hour massage therapy per day", "3 sesi terapi pijat 1 jam per hari"),
        ],
        "exclusions_private": [
            L("Flight tickets", "Tiket pesawat"),
            L("Hotel & accommodations before and after the cruise",
              "Hotel & akomodasi sebelum dan sesudah pelayaran"),
            L("Alcoholic beverages", "Minuman beralkohol"),
            L("Tips for the crew (recommended 10% of the cruise price)",
              "Tip untuk kru (disarankan 10% dari harga cruise)"),
            L("Travel and diving insurance", "Asuransi perjalanan dan diving"),
            L("Diving certifications", "Sertifikasi diving"),
            L("Dive computer & torch", "Dive computer & senter selam"),
            L("Fuel surcharge when indicated", "Biaya tambahan bahan bakar jika ada"),
            L("Additional massage therapy", "Terapi pijat tambahan"),
        ],
        "inclusions_sharing": [
            L("Private cabin or private boat", "Kabin pribadi atau kapal pribadi"),
            L("Local transfers to/from airport to port", "Transfer lokal dari/ke bandara menuju pelabuhan"),
            L("Full board, freshly cooked meals & snacks", "Full board, makanan segar yang dimasak langsung & snack"),
            L("Soft drinks, tea, coffee, espresso", "Minuman ringan, teh, kopi, espresso"),
            L("Snorkeling & diving gear, 2 double kayaks, 4 double stand up paddles, volleyball beach ball, "
              "card games, yoga mats, etc.",
              "Peralatan snorkeling & diving, 2 kayak ganda, 4 papan stand up paddle ganda, bola voli pantai, "
              "permainan kartu, yoga mat, dll."),
            L("Indonesian / English speaking expedition leader",
              "Pemandu ekspedisi berbahasa Indonesia / Inggris"),
            L("National Park fees, all land excursions on the schedule and guide fee",
              "Biaya Taman Nasional, semua ekskursi darat sesuai jadwal dan biaya pemandu"),
            L("Nitrox for certified divers", "Nitrox untuk penyelam bersertifikat"),
            L("Dive master's and snorkeling guides", "Dive master dan pemandu snorkeling"),
        ],
        "exclusions_sharing": [
            L("Flight tickets", "Tiket pesawat"),
            L("Hotel & accommodations before and after the cruise",
              "Hotel & akomodasi sebelum dan sesudah pelayaran"),
            L("Alcoholic beverages", "Minuman beralkohol"),
            L("Tips for the crew (recommended 10% of the cruise price)",
              "Tip untuk kru (disarankan 10% dari harga cruise)"),
            L("Travel and diving insurance", "Asuransi perjalanan dan diving"),
            L("Diving course (on demand, private charter only)",
              "Kursus diving (atas permintaan, khusus private charter)"),
            L("Dive computer & torch", "Dive computer & senter selam"),
            L("Fuel surcharge when indicated", "Biaya tambahan bahan bakar jika ada"),
        ],
        "gallery": ["vessel-hero", "aerial-vessel", "golden-hour", "anchored-komodo", "lounge-interior",
                    "dining-lantern", "deck-sails", "activities-paddleboard", "massage-beach",
                    "vessel-under-sail", "champagne-service", "bowsprit-net-relax", "kayaking-aerial",
                    "snorkeling-underwater", "kayak-lagoon", "beach-bonfire-sunset", "beach-dining-setup",
                    "beach-cabana-aerial", "beach-umbrella-lounge"],
    },
    "aliikai-voyage": {
        "crew": "12",
        "destination": L("Komodo, Raja Ampat, Alor & Spice Islands", "Komodo, Raja Ampat, Alor & Kepulauan Rempah"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Aliikai is a 40-metre phinisi meticulously crafted and refitted in 2020 by more than a dozen master "
            "carpenters in the village of Bulukumba, South Sulawesi. Fusing centuries of authentic Indonesian "
            "boat-building heritage with a modern luxury lifestyle, she carries up to 15 guests across seven "
            "spacious cabins spread over three decks, cared for by a dedicated crew of 12 and an expedition "
            "leader. Aliikai offers a limited number of voyages each year for small groups, couples and "
            "honeymooners seeking a tailor-made expedition through Indonesia's wildest archipelago.",
            "Aliikai adalah kapal phinisi sepanjang 40 meter yang dibangun dan direfit dengan cermat pada tahun "
            "2020 oleh lebih dari selusin tukang kayu ahli di desa Bulukumba, Sulawesi Selatan. Memadukan warisan "
            "pembuatan kapal Indonesia yang autentik dengan gaya hidup mewah modern, kapal ini menampung hingga "
            "15 tamu di tujuh kabin luas yang tersebar di tiga dek, dirawat oleh kru berdedikasi berjumlah 12 "
            "orang dan seorang expedition leader. Aliikai menawarkan jumlah voyage terbatas setiap tahunnya "
            "untuk grup kecil, pasangan, dan pasangan bulan madu yang mencari ekspedisi tailor-made melintasi "
            "kepulauan Indonesia yang paling liar."),
        "facilities_short": L(
            "An air-conditioned indoor lounge and dining room invites al fresco dinners under the stars, while "
            "the spacious sky deck is made for morning yoga, sunbathing and movie nights with complimentary "
            "popcorn. Aliikai is fully equipped for the most adventurous divers, with a dedicated dive center, "
            "plus kayaks, stand-up paddleboards, and gear for snorkelling, trekking and birdwatching along the "
            "way.",
            "Lounge indoor ber-AC dan ruang makan mengundang makan malam al fresco di bawah bintang, sementara "
            "sky deck yang luas cocok untuk yoga pagi, berjemur, dan malam nonton film dengan popcorn gratis. "
            "Aliikai sepenuhnya dilengkapi untuk penyelam paling petualang, dengan dive center khusus, serta "
            "kayak, stand-up paddleboard, dan peralatan untuk snorkeling, trekking, dan birdwatching."),
        "cabins": [
            {"photos": ["cabin-fam-1", "cabin-fam-2", "cabin-fam-3"],
             "name": L("Fam Cabin", "Kabin Fam"), "count": 1,
             "features": [L("Owner's Suite", "Suite Owner"),
                          L("King Bed, Convertible to Twin Beds", "Ranjang King, Dapat Diubah Menjadi Twin"),
                          L("Private Balcony", "Balkon Pribadi"),
                          L("Main Deck", "Dek Utama"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-kei-1", "cabin-kei-2", "cabin-kei-3"],
             "name": L("Kei Cabin", "Kabin Kei"), "count": 1,
             "features": [L("Owner's Suite", "Suite Owner"),
                          L("King Bed, Convertible to Twin Beds", "Ranjang King, Dapat Diubah Menjadi Twin"),
                          L("Private Balcony", "Balkon Pribadi"),
                          L("Upper Deck", "Dek Atas"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-koon-1", "cabin-koon-2", "cabin-koon-3"],
             "name": L("Koon Cabin", "Kabin Koon"), "count": 1,
             "features": [L("Deluxe Ocean View with Windows", "Deluxe Ocean View dengan Jendela"),
                          L("Queen Bed, Convertible to Twin Beds", "Ranjang Queen, Dapat Diubah Menjadi Twin"),
                          L("Upper Deck", "Dek Atas"),
                          L("Extra Privacy", "Privasi Ekstra"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-savu-1", "cabin-savu-2", "cabin-savu-3"],
             "name": L("Savu Cabin", "Kabin Savu"), "count": 1,
             "features": [L("Deluxe Ocean View with Windows", "Deluxe Ocean View dengan Jendela"),
                          L("Queen Bed, Convertible to Twin Beds", "Ranjang Queen, Dapat Diubah Menjadi Twin"),
                          L("Upper Deck", "Dek Atas"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-porthole-1", "cabin-porthole-2", "cabin-porthole-3"],
             "name": L("Dayak Cabin", "Kabin Dayak"), "count": 1,
             "features": [L("Ocean View with Portholes", "Ocean View dengan Portholes"),
                          L("Queen Bed", "Ranjang Queen"),
                          L("Lower Deck", "Dek Bawah"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-porthole-1", "cabin-porthole-2", "cabin-porthole-3"],
             "name": L("Abui Cabin", "Kabin Abui"), "count": 1,
             "features": [L("Ocean View with Portholes", "Ocean View dengan Portholes"),
                          L("Queen Bed", "Ranjang Queen"),
                          L("Lower Deck", "Dek Bawah"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-porthole-1", "cabin-porthole-2", "cabin-porthole-3"],
             "name": L("Asmat Cabin", "Kabin Asmat"), "count": 1,
             "features": [L("Unique Bow Cabin, Ocean View with Portholes", "Kabin Haluan Unik, Ocean View dengan Portholes"),
                          L("Queen Bed with Additional Sofa Bed", "Ranjang Queen dengan Sofa Bed Tambahan"),
                          L("Lower Deck", "Dek Bawah"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Phinisi Schooner Yacht", "Kapal Phinisi Schooner")),
            (L("Dimension", "Dimensi"), "40 m"),
            (L("Refit Year", "Tahun Refit"), "2020"),
            (L("Crew", "Kru"), "12"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter or Shared Voyage", "Private Charter atau Shared Voyage")),
        ],
        "seasons": [
            (L("Private Voyage", "Private Voyage"), "", "USD 10,500", None),
            (L("2027", "2027"), "", "USD 10,900", None),
        ],
        "charter_notes": [
            (L("Komodo", "Komodo"), L("Min. 3 Nights", "Min. 3 Malam")),
            (L("Other Destinations", "Destinasi Lainnya"), L("Min. 7 Nights", "Min. 7 Malam")),
        ],
        "shared_cabins": [
            (L("Owner Cabin (per person)", "Kabin Owner (per orang)"), "USD 1,090"),
            (L("Oceanview with Windows (per person)", "Oceanview dengan Jendela (per orang)"), "USD 950"),
            (L("Oceanview with Porthole (per person)", "Oceanview dengan Porthole (per orang)"), "USD 790"),
        ],
        "vat_percent": 11,
        "inclusions": [
            L("Private cabin or private boat", "Kabin pribadi atau kapal pribadi"),
            L("Local transfers to/from airport to port", "Transfer lokal dari/ke bandara menuju pelabuhan"),
            L("Full board, freshly cooked meals & snacks", "Full board, makanan dan camilan yang dimasak segar"),
            L("Soft drinks, tea, coffee, espresso", "Minuman ringan, teh, kopi, espresso"),
            L("Snorkeling & diving gear, 2 double kayaks, 4 double stand up paddles, volleyball beach ball, "
              "card games, yoga mats, etc.",
              "Alat snorkeling & diving, 2 kayak ganda, 4 stand up paddle ganda, bola voli pantai, permainan "
              "kartu, matras yoga, dll."),
            L("Indonesian / English speaking expedition leader", "Expedition leader berbahasa Indonesia / Inggris"),
            L("National Park fees, all land excursions on the schedule and guide fee",
              "Biaya Taman Nasional, seluruh ekskursi darat sesuai jadwal dan biaya pemandu"),
            L("Nitrox for certified divers", "Nitrox untuk penyelam bersertifikat"),
            L("Dive master and snorkeling guide", "Dive master dan pemandu snorkeling"),
        ],
        "exclusions": [
            L("Flight tickets", "Tiket pesawat"),
            L("Hotel & accommodations before and after the cruise", "Hotel & akomodasi sebelum dan sesudah cruise"),
            L("Alcoholic beverages", "Minuman beralkohol"),
            L("Tips for the crew (recommended 10% of the cruise price)",
              "Tip untuk kru (disarankan 10% dari harga cruise)"),
            L("Travel and diving insurance", "Asuransi perjalanan dan diving"),
            L("Diving course (on demand)", "Kursus diving (atas permintaan)"),
            L("Dive computer", "Dive computer"),
            L("Fuel surcharge when indicated", "Biaya tambahan bahan bakar jika berlaku"),
        ],
        "faq": [
            (L("What type of yacht is Aliikai?", "Apa jenis kapal Aliikai?"),
             L("Aliikai is a 40-metre phinisi, meticulously crafted and refitted in 2020 by master carpenters in "
               "Bulukumba, South Sulawesi, fusing authentic Indonesian boat-building heritage with modern "
               "luxury.",
               "Aliikai adalah kapal phinisi sepanjang 40 meter, dibangun dan direfit dengan cermat pada 2020 "
               "oleh tukang kayu ahli di Bulukumba, Sulawesi Selatan, memadukan warisan pembuatan kapal "
               "Indonesia yang autentik dengan kemewahan modern.")),
            (L("How many guests can Aliikai accommodate?", "Berapa jumlah tamu yang dapat ditampung Aliikai?"),
             L("Aliikai welcomes up to 15 guests across 7 cabins spread over three decks: Fam and Kei (Owner's "
               "Suites), Koon and Savu (Deluxe Ocean View), and Dayak, Abui and Asmat (Ocean View with "
               "Portholes).",
               "Aliikai menampung hingga 15 tamu di 7 kabin yang tersebar di tiga dek: Fam dan Kei (Suite "
               "Owner), Koon dan Savu (Deluxe Ocean View), serta Dayak, Abui, dan Asmat (Ocean View dengan "
               "Portholes).")),
            (L("Is Aliikai available for private charter or shared voyages?", "Apakah Aliikai tersedia untuk private charter atau shared voyage?"),
             L("Both. Aliikai can be chartered exclusively as a whole yacht, or booked by the cabin on a shared "
               "voyage.",
               "Keduanya. Aliikai dapat dicarter secara eksklusif sebagai satu kapal penuh, atau dipesan per "
               "kabin pada shared voyage.")),
            (L("Is there a minimum number of nights for a charter?", "Apakah ada jumlah malam minimum untuk charter?"),
             L("Yes — a minimum of 3 nights for Komodo voyages, and 7 nights for other destinations such as "
               "Raja Ampat, Alor and the Spice Islands.",
               "Ya — minimum 3 malam untuk voyage Komodo, dan 7 malam untuk destinasi lain seperti Raja Ampat, "
               "Alor, dan Kepulauan Rempah.")),
            (L("What destinations does Aliikai sail to?", "Destinasi apa saja yang disinggahi Aliikai?"),
             L("Aliikai cruises Raja Ampat, Komodo Island, Alor and the Banda Sea, immersing guests in some of "
               "Indonesia's most spectacular islands and marine life.",
               "Aliikai berlayar ke Raja Ampat, Pulau Komodo, Alor, dan Laut Banda, membawa tamu menjelajahi "
               "beberapa pulau dan kehidupan laut paling spektakuler di Indonesia.")),
            (L("What activities are available on board?", "Aktivitas apa saja yang tersedia di kapal?"),
             L("Guests can enjoy kayaking, stand-up paddleboarding, diving, snorkelling, trekking and "
               "birdwatching, plus onboard massage and movie nights on the sky deck.",
               "Tamu dapat menikmati kayak, stand-up paddleboard, diving, snorkeling, trekking, dan "
               "birdwatching, serta pijat di kapal dan malam nonton film di sky deck.")),
            (L("Is Aliikai equipped for diving?", "Apakah Aliikai dilengkapi untuk diving?"),
             L("Yes, Aliikai has a dedicated dive center fully equipped for the most adventurous divers.",
               "Ya, Aliikai memiliki dive center khusus yang sepenuhnya dilengkapi untuk penyelam paling "
               "petualang.")),
            (L("How many crew members are onboard?", "Berapa jumlah kru di kapal?"),
             L("A dedicated team of 12 experienced Indonesian crew members and an expedition leader are "
               "onboard, showcasing flavorful dishes inspired by locally sourced Indonesian ingredients.",
               "Tim berdedikasi berjumlah 12 kru Indonesia yang berpengalaman dan seorang expedition leader "
               "berada di kapal, menyajikan hidangan lezat yang terinspirasi dari bahan-bahan lokal Indonesia.")),
            (L("Are the cabins' beds convertible?", "Apakah ranjang di kabin dapat diubah?"),
             L("Yes, the king and queen size beds in the Fam, Kei, Koon and Savu cabins can be converted into "
               "twin beds on demand.",
               "Ya, ranjang king dan queen di kabin Fam, Kei, Koon, dan Savu dapat diubah menjadi twin bed "
               "sesuai permintaan.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "gallery": ["paddleboard-aerial", "beach-volleyball", "bowsprit-lookout", "beach-cabana-aerial",
                    "beach-dinner-dusk", "deck-lounge-day", "aft-deck-lounge", "sunset-dining-table",
                    "deck-dining-lounge", "saloon-lounge", "sunset-sail",
                    "vessel-hero", "paddleboard-vessel", "aerial-sail", "beach-dinner-lanterns",
                    "crew-service-sunset", "sunset-dining", "sky-lounge-night", "breakfast-spread",
                    "dive-center", "padar-island"],
    },
    "samsara-samudra": {
        "crew": "16",
        "destination": L("Komodo, Raja Ampat & Spice Islands", "Komodo, Raja Ampat & Kepulauan Rempah"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Inspired by Indonesia's long seafaring heritage, Samsara Samudra is a custom-built phinisi crafted "
            "from natural wood by local master boatbuilders, whose work reveals the intricacy of Indonesian "
            "craftsmanship. Across three decks, generous spaces and an attentive crew of 16 carry up to 12 "
            "guests through quiet anchorages and remote islands at an unhurried pace, offering a personal, "
            "private-charter journey through the archipelago's secluded corners.",
            "Terinspirasi oleh warisan bahari Indonesia yang panjang, Samsara Samudra adalah kapal phinisi "
            "custom-built yang dibuat dari kayu alami oleh pengrajin kapal lokal, yang karyanya menampilkan "
            "kerumitan kerajinan khas Indonesia. Di tiga dek, ruang yang luas dan kru berdedikasi berjumlah 16 "
            "orang membawa hingga 12 tamu menyusuri tempat berlabuh yang tenang dan pulau-pulau terpencil dengan "
            "ritme santai, menghadirkan perjalanan private charter yang personal melintasi sudut-sudut "
            "tersembunyi kepulauan Nusantara."),
        "facilities_short": L(
            "Onboard, guests find an indoor and outdoor dining area, a bar and lounge, an indoor spa treatment "
            "room, a karaoke facility, laundry service and daily housekeeping. For time in the water there are "
            "sea kayaks, a wakeboard, paddle boards, water skis, diving and snorkelling equipment, and Nitrox "
            "for certified divers.",
            "Di kapal, tamu akan menemukan area makan indoor dan outdoor, bar dan lounge, ruang perawatan spa "
            "indoor, fasilitas karaoke, layanan laundry, dan housekeeping harian. Untuk aktivitas air tersedia "
            "sea kayak, wakeboard, paddle board, water ski, peralatan diving dan snorkeling, serta Nitrox untuk "
            "penyelam bersertifikat."),
        "cabins": [
            {"photos": ["cabin-master-1", "cabin-master-2", "cabin-master-3"],
             "name": L("Master Suite", "Kabin Master Suite"), "count": 1,
             "features": [L("34.7 sqm, King Bed", "34.7 sqm, Ranjang King"),
                          L("Upper Deck", "Dek Atas"),
                          L("Freestanding Bathtub", "Bathtub Freestanding"),
                          L("Private Balcony", "Balkon Pribadi"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-luxury-1", "cabin-luxury-2", "cabin-luxury-3"],
             "name": L("Luxury Suite", "Kabin Luxury Suite"), "count": 1,
             "features": [L("14.6 sqm, Sea View", "14.6 sqm, Pemandangan Laut"),
                          L("Upper Deck", "Dek Atas"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
            {"photos": ["cabin-deluxe-1", "cabin-deluxe-2", "cabin-deluxe-3"],
             "name": L("Deluxe Suite", "Kabin Deluxe Suite"), "count": 4,
             "features": [L("13.2 sqm", "13.2 sqm"),
                          L("Lower Deck", "Dek Bawah"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Air Conditioning", "AC")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Phinisi Schooner Yacht", "Kapal Phinisi Schooner")),
            (L("Dimension", "Dimensi"), "42 m x 8.5 m"),
            (L("Cruising Speed", "Kecepatan Jelajah"), L("8 knots", "8 knot")),
            (L("Crew", "Kru"), "16"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter Only", "Hanya Private Charter")),
        ],
        "seasons": [
            (L("Komodo", "Komodo"), L("April - September", "April - September"), "USD 11,000", 3),
            (L("Raja Ampat", "Raja Ampat"), L("October - March", "Oktober - Maret"), "USD 11,000", 5),
            (L("Spice Islands", "Kepulauan Rempah"), L("April - November", "April - November"), "USD 11,000", 5),
        ],
        "vat_percent": 11,
        "inclusions": [
            L("Crew services", "Layanan kru"),
            L("Meals and snacks", "Makanan dan snack"),
            L("Water, soft drinks, juices, tea and coffee", "Air, minuman ringan, jus, teh, dan kopi"),
            L("Diving for certified divers", "Diving untuk penyelam bersertifikat"),
            L("Use of water sports equipment", "Penggunaan peralatan watersports"),
            L("Excursions", "Ekskursi"),
            L("Harbour and national park fees", "Biaya pelabuhan dan taman nasional"),
            L("Local airport transfers", "Transfer lokal bandara"),
            L("Fuel", "Bahan bakar"),
        ],
        "exclusions": [
            L("Alcoholic beverages", "Minuman beralkohol"),
            L("Spa treatments", "Perawatan spa"),
            L("Diving certification courses", "Kursus sertifikasi diving"),
            L("Personal travel or diving insurance", "Asuransi perjalanan atau diving pribadi"),
        ],
        "faq": [
            (L("What type of yacht is Samsara Samudra?", "Apa jenis kapal Samsara Samudra?"),
             L("Samsara Samudra is a custom-built phinisi-style yacht, combining the heritage of traditional "
               "Indonesian boatbuilding with contemporary comfort across three decks.",
               "Samsara Samudra adalah kapal bergaya phinisi custom-built, memadukan warisan pembuatan kapal "
               "tradisional Indonesia dengan kenyamanan kontemporer di tiga dek.")),
            (L("How many cabins does Samsara Samudra have?", "Berapa jumlah kabin di Samsara Samudra?"),
             L("Six spacious guest suites accommodating up to 12 guests: one Master Suite and one Luxury Suite "
               "on the Upper Deck, and four Deluxe Suites on the Lower Deck.",
               "Enam kabin tamu yang luas menampung hingga 12 tamu: satu Master Suite dan satu Luxury Suite di "
               "Dek Atas, serta empat Deluxe Suite di Dek Bawah.")),
            (L("Is Samsara Samudra suitable for families and children?", "Apakah Samsara Samudra cocok untuk keluarga dan anak-anak?"),
             L("Yes. Samsara Samudra is designed for shared experiences with family and friends, with activities "
               "such as swimming, snorkelling, kayaking, island excursions and cultural experiences.",
               "Ya. Samsara Samudra dirancang untuk pengalaman bersama keluarga dan teman, dengan aktivitas "
               "seperti berenang, snorkeling, kayak, ekskursi pulau, dan pengalaman budaya.")),
            (L("Is Samsara Samudra available for private charter or shared cabins?", "Apakah Samsara Samudra tersedia untuk private charter atau shared cabin?"),
             L("Samsara Samudra is available exclusively as a private charter, allowing guests to reserve the "
               "entire yacht for their own group.",
               "Samsara Samudra tersedia secara eksklusif sebagai private charter, memungkinkan tamu memesan "
               "seluruh kapal untuk grup mereka sendiri.")),
            (L("What activities and water toys are available on board?", "Aktivitas dan water toys apa saja yang tersedia di kapal?"),
             L("Scuba diving, snorkelling, kayaking, stand-up paddleboarding, waterskiing and wakeboarding, plus "
               "island excursions, trekking and birdwatching ashore.",
               "Scuba diving, snorkeling, kayak, stand-up paddleboard, water ski, dan wakeboard, serta ekskursi "
               "pulau, trekking, dan birdwatching di darat.")),
            (L("Are food, drinks and crew services included in the charter price?", "Apakah makanan, minuman, dan layanan kru termasuk dalam harga charter?"),
             L("Yes. The charter includes crew services, meals and snacks, water, soft drinks, juices, tea and "
               "coffee, diving for certified divers, water sports equipment, excursions, harbour and national "
               "park fees, local airport transfers, and fuel. Alcoholic beverages, spa treatments, diving "
               "certification courses and personal insurance are excluded.",
               "Ya. Harga charter termasuk layanan kru, makanan dan snack, air, minuman ringan, jus, teh, dan "
               "kopi, diving untuk penyelam bersertifikat, peralatan watersports, ekskursi, biaya pelabuhan dan "
               "taman nasional, transfer lokal bandara, dan bahan bakar. Minuman beralkohol, perawatan spa, "
               "kursus sertifikasi diving, dan asuransi pribadi tidak termasuk.")),
            (L("Is there a minimum number of nights for a charter?", "Apakah ada jumlah malam minimum untuk charter?"),
             L("Yes — a minimum of 3 nights for Komodo voyages, and 5 nights for Raja Ampat or the Spice "
               "Islands.",
               "Ya — minimum 3 malam untuk voyage Komodo, dan 5 malam untuk Raja Ampat atau Kepulauan Rempah.")),
            (L("What destinations does Samsara Samudra sail to?", "Destinasi apa saja yang disinggahi Samsara Samudra?"),
             L("Samsara Samudra sails through Komodo National Park, Raja Ampat and the Spice Islands (Maluku), "
               "from rugged island wilderness to karst lagoons and volcanic landscapes steeped in trade history.",
               "Samsara Samudra berlayar melintasi Taman Nasional Komodo, Raja Ampat, dan Kepulauan Rempah "
               "(Maluku), dari wilayah pulau yang liar hingga laguna karst dan lanskap vulkanik yang sarat "
               "sejarah perdagangan.")),
        ],
        "gallery": ["bow-lounge-sunset", "deck-breakfast", "side-deck-golden-hour", "indoor-lounge",
                    "raja-ampat-islands", "komodo-dragon", "komodo-pink-beach", "diving",
                    "paddleboarding", "night-beach-dinner"],
    },
    "seahorse": {
        "crew": "16",
        "destination": L("Komodo National Park & Raja Ampat", "Taman Nasional Komodo & Raja Ampat"),
        "depart": L("Departs Labuan Bajo or Sorong", "Berangkat dari Labuan Bajo atau Sorong"),
        "about": L(
            "Built in 2005 and entirely refurbished in 2018, Seahorse is a spacious wooden phinisi built by "
            "divers, for divers. She accommodates 16 guests across 5 twin and 3 double-bed cabins, attended by "
            "a crew of 12 plus 4 dive masters. Seahorse runs dedicated scuba diving liveaboard cruises through "
            "Komodo National Park and Raja Ampat, pairing traditional Indonesian craftsmanship with the comfort "
            "and safety systems expected of one of Indonesia's best-regarded dive boats.",
            "Dibangun pada 2005 dan direnovasi total pada 2018, Seahorse adalah kapal phinisi kayu yang luas, "
            "dibangun oleh penyelam untuk penyelam. Kapal ini menampung 16 tamu di 5 kabin twin dan 3 kabin "
            "double, dirawat oleh kru berjumlah 12 orang ditambah 4 dive master. Seahorse menjalankan cruise "
            "liveaboard scuba diving khusus melintasi Taman Nasional Komodo dan Raja Ampat, memadukan kerajinan "
            "tradisional Indonesia dengan sistem kenyamanan dan keamanan yang diharapkan dari salah satu kapal "
            "diving terbaik di Indonesia."),
        "facilities_short": L(
            "Onboard, guests find an air-conditioned restaurant, a sun deck, an outdoor front sitting and "
            "lounge area, and a spacious camera room for underwater photography gear. Two 22-foot custom-built "
            "aluminum tender boats make getting in and out of the water easy, Nitrox is available, and towels "
            "and toiletries are provided in every cabin.",
            "Di kapal, tamu akan menemukan restoran ber-AC, sun deck, area duduk dan lounge outdoor di depan, "
            "serta camera room yang luas untuk peralatan foto bawah air. Dua tender boat aluminium custom-built "
            "sepanjang 22 kaki memudahkan naik-turun dari laut, Nitrox tersedia, dan handuk serta perlengkapan "
            "mandi disediakan di setiap kabin."),
        "cabins": [
            {"photos": ["cabin-double-1", "cabin-double-2", "cabin-double-3"],
             "name": L("Double Bed Cabin", "Kabin Double Bed"), "count": 3,
             "features": [L("Sea View", "Pemandangan Laut"),
                          L("Double Bed", "Ranjang Double"),
                          L("Individually Controlled Air Conditioning", "AC yang Dapat Diatur Sendiri"),
                          L("En-Suite Bathroom with Hot Water", "Kamar Mandi En-Suite dengan Air Panas"),
                          L("Towels & Toiletries Provided", "Handuk & Perlengkapan Mandi Disediakan")]},
            {"photos": ["cabin-twin-1", "cabin-twin-2", "cabin-twin-3"],
             "name": L("Twin Bed Cabin", "Kabin Twin Bed"), "count": 5,
             "features": [L("Lower Deck", "Dek Bawah"),
                          L("Twin Beds", "Ranjang Twin"),
                          L("Individually Controlled Air Conditioning", "AC yang Dapat Diatur Sendiri"),
                          L("En-Suite Bathroom with Hot Water", "Kamar Mandi En-Suite dengan Air Panas"),
                          L("Towels & Toiletries Provided", "Handuk & Perlengkapan Mandi Disediakan")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Wooden Phinisi", "Phinisi Kayu")),
            (L("Dimension", "Dimensi"), "33 m x 8.5 m"),
            (L("Draft", "Draft"), "3.5 m"),
            (L("Launch Year", "Tahun Peluncuran"), L("2005 (refurbished 2018)", "2005 (direnovasi 2018)")),
            (L("Cruising Speed", "Kecepatan Jelajah"), L("7-8 knots", "7-8 knot")),
            (L("Crew", "Kru"), "16"),
            (L("Charter Type", "Tipe Charter"), L("Shared Cabin or Private Charter", "Shared Cabin atau Private Charter")),
        ],
        "seasons": [
            (L("Komodo National Park", "Taman Nasional Komodo"), "", "EUR 545", 9),
            (L("Raja Ampat", "Raja Ampat"), "", "EUR 545", 11),
        ],
        "price_note": L(
            "Rates are per guest, per night, in a shared twin or double cabin, converted from Wallacea Dive "
            "Cruise's published per-trip pricing on fixed-itinerary departures. Full private charter of the "
            "vessel is available on request, with group discounts from 8 guests; no solo supplement applies if "
            "you agree to share a cabin.",
            "Harga per tamu, per malam, dalam kabin twin atau double berbagi, dikonversi dari harga per-trip "
            "yang dipublikasikan Wallacea Dive Cruise untuk keberangkatan dengan itinerary tetap. Private "
            "charter penuh atas kapal tersedia berdasarkan permintaan, dengan diskon grup mulai dari 8 tamu; "
            "tidak ada tambahan biaya solo jika bersedia berbagi kabin."),
        "inclusions": [
            L("Airport-boat transfers from/to the nearest airport", "Transfer bandara-kapal dari/ke bandara terdekat"),
            L("Accommodation in a double cabin or shared twin cabin", "Akomodasi di kabin double atau kabin twin berbagi"),
            L("All meals & snacks, drinking water, soft drinks and hot drinks",
              "Semua makanan & snack, air minum, minuman ringan, dan minuman hangat"),
            L("All guided dives (1 guide per 4 divers maximum)", "Semua dive dengan pemandu (maks. 1 pemandu per 4 penyelam)"),
            L("Aluminum tanks (12 litres), weights and belts", "Tabung aluminium (12 liter), beban, dan sabuk"),
            L("Nitrox", "Nitrox"),
            L("Unlimited Starlink internet onboard", "Internet Starlink tanpa batas di kapal"),
        ],
        "exclusions": [
            L("International and domestic flights", "Penerbangan internasional dan domestik"),
            L("Alcoholic beverages (you may bring your own)", "Minuman beralkohol (boleh membawa sendiri)"),
            L("Diving equipment rental", "Sewa peralatan diving"),
            L("100 cf (15 litres) tank", "Tabung 100 cf (15 liter)"),
            L("Park and port fees", "Biaya taman nasional dan pelabuhan"),
            L("Crew gratuities", "Tip kru"),
            L("Massage", "Pijat"),
        ],
        "faq": [
            (L("What type of boat is Seahorse?", "Apa jenis kapal Seahorse?"),
             L("Seahorse is a traditional 33-metre wooden phinisi, built in 2005 and entirely refurbished in "
               "2018, built by divers for dedicated scuba diving liveaboard trips.",
               "Seahorse adalah phinisi kayu tradisional sepanjang 33 meter, dibangun pada 2005 dan direnovasi "
               "total pada 2018, dibangun oleh penyelam untuk perjalanan liveaboard scuba diving.")),
            (L("How many guests and cabins does Seahorse have?", "Berapa jumlah tamu dan kabin di Seahorse?"),
             L("Seahorse accommodates 16 guests in 8 cabins — 5 twin-bed cabins and 3 double-bed cabins — all "
               "with individually controlled air conditioning and en-suite bathrooms with hot water.",
               "Seahorse menampung 16 tamu di 8 kabin — 5 kabin twin dan 3 kabin double — semuanya dilengkapi "
               "AC yang dapat diatur sendiri dan kamar mandi en-suite dengan air panas.")),
            (L("Can I charter the whole boat privately?", "Bisakah saya mencarter seluruh kapal secara privat?"),
             L("Yes, full private charter is possible for clubs, families or photography groups, with group "
               "discounts available from 8 guests.",
               "Ya, private charter penuh dimungkinkan untuk klub, keluarga, atau grup fotografi, dengan diskon "
               "grup tersedia mulai dari 8 tamu.")),
            (L("Do solo travelers pay a supplement?", "Apakah traveler solo dikenakan biaya tambahan?"),
             L("No supplement applies if you agree to share a cabin; cabins are assigned based on gender.",
               "Tidak ada biaya tambahan jika bersedia berbagi kabin; kabin ditentukan berdasarkan gender.")),
            (L("What destinations does Seahorse cruise?", "Destinasi apa saja yang disinggahi Seahorse?"),
             L("Seahorse runs liveaboard dive cruises through Komodo National Park (around 9 nights, departing "
               "Labuan Bajo) and Raja Ampat (around 11-13 nights, departing Sorong).",
               "Seahorse menjalankan cruise liveaboard diving melintasi Taman Nasional Komodo (sekitar 9 malam, "
               "berangkat dari Labuan Bajo) dan Raja Ampat (sekitar 11-13 malam, berangkat dari Sorong).")),
            (L("What is included in the diving?", "Apa saja yang termasuk dalam diving?"),
             L("All guided dives are included, with a maximum of 1 guide per 4 divers, aluminum 12-litre tanks, "
               "weights, belts and Nitrox for certified Nitrox divers.",
               "Semua dive dengan pemandu sudah termasuk, dengan maksimal 1 pemandu per 4 penyelam, tabung "
               "aluminium 12 liter, beban, sabuk, dan Nitrox untuk penyelam bersertifikat Nitrox.")),
            (L("Is there a minimum age to join?", "Apakah ada batas usia minimum untuk ikut?"),
             L("Guests under 16 years old are welcome on a case-by-case basis — contact us to discuss.",
               "Tamu di bawah 16 tahun dapat bergabung berdasarkan persetujuan kasus per kasus — hubungi kami "
               "untuk mendiskusikannya.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "gallery": ["vessel-aerial", "vessel-landscape", "sailing", "exterior-detail", "dive-deck",
                    "restaurant", "sundeck", "dive-preparation", "kayaking", "night-at-seahorse"],
    },
    "ambai": {
        "crew": "18",
        "destination": L("Halmahera & Raja Ampat", "Halmahera & Raja Ampat"),
        "depart": L("Departs Ternate or Sorong", "Berangkat dari Ternate atau Sorong"),
        "about": L(
            "In operation since July 2012, Ambai is a 32-metre liveaboard built specifically for diving from "
            "ironwood and other tropical hardwood. She hosts 16 divers across 8 boutique cabins, attended by a "
            "crew of 18 always on hand to load and unload heavy dive gear so guests can simply enjoy the dives. "
            "A large dive deck at the rear of the main deck gives easy, direct access to the dive platform, "
            "which can receive all three dive tenders at once, and a dedicated camera room looks after "
            "photography and videography equipment.",
            "Beroperasi sejak Juli 2012, Ambai adalah kapal liveaboard sepanjang 32 meter yang dibangun khusus "
            "untuk diving dari kayu besi dan kayu keras tropis lainnya. Kapal ini menampung 16 penyelam di 8 "
            "kabin butik, dirawat oleh kru berjumlah 18 orang yang selalu siap memuat dan membongkar peralatan "
            "diving yang berat agar tamu cukup menikmati penyelaman. Dive deck besar di belakang main deck "
            "memberikan akses langsung dan mudah ke dive platform, yang dapat menampung ketiga dive tender "
            "sekaligus, dan camera room khusus menjaga peralatan fotografi dan videografi."),
        "facilities_short": L(
            "The air-conditioned restaurant on the main deck doubles as the dive-briefing room, with a large "
            "flat screen for reviewing the day's photos and footage. An inside lounge, large shaded deck areas "
            "and a sun deck complete the common areas, alongside 3 tender boats, Nitrox, and complimentary "
            "towels and toiletries in every cabin.",
            "Restoran ber-AC di main deck juga berfungsi sebagai ruang briefing sebelum menyelam, dilengkapi "
            "layar lebar untuk menampilkan foto dan video hasil tangkapan hari itu. Lounge indoor, area dek "
            "berteduh yang luas, dan sun deck melengkapi area bersama, bersama 3 tender boat, Nitrox, serta "
            "handuk dan perlengkapan mandi gratis di setiap kabin."),
        "cabins": [
            {"photos": ["cabin-seaview-1", "cabin-seaview-2", "cabin-seaview-3"],
             "name": L("Sea View Cabin", "Kabin Sea View"), "count": 2,
             "features": [L("Upper Deck", "Dek Atas"),
                          L("Double Bed", "Ranjang Double"),
                          L("Individually Controlled Air Conditioning", "AC yang Dapat Diatur Sendiri"),
                          L("En-Suite Bathroom with Hot Water", "Kamar Mandi En-Suite dengan Air Panas"),
                          L("Towels & Toiletries Provided", "Handuk & Perlengkapan Mandi Disediakan")]},
            {"photos": ["cabin-lowerdeck-1", "cabin-lowerdeck-2"],
             "name": L("Lower Deck Cabin", "Kabin Lower Deck"), "count": 6,
             "features": [L("Lower Deck", "Dek Bawah"),
                          L("Double, Double + Single, or Twin Configuration", "Konfigurasi Double, Double + Single, atau Twin"),
                          L("Individually Controlled Air Conditioning", "AC yang Dapat Diatur Sendiri"),
                          L("En-Suite Bathroom with Hot Water", "Kamar Mandi En-Suite dengan Air Panas"),
                          L("Towels & Toiletries Provided", "Handuk & Perlengkapan Mandi Disediakan")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Wooden Liveaboard", "Liveaboard Kayu")),
            (L("Dimension", "Dimensi"), "32 m x 8 m"),
            (L("Draft", "Draft"), "2.5 m"),
            (L("Launch Year", "Tahun Peluncuran"), "2012"),
            (L("Cruising Speed", "Kecepatan Jelajah"), L("8 knots", "8 knot")),
            (L("Crew", "Kru"), "18"),
            (L("Charter Type", "Tipe Charter"), L("Shared Cabin or Private Charter", "Shared Cabin atau Private Charter")),
        ],
        "seasons": [
            (L("Halmahera", "Halmahera"), "", "EUR 545", 9),
            (L("Raja Ampat", "Raja Ampat"), "", "EUR 545", 12),
        ],
        "price_note": L(
            "Rates are per guest, per night, in a shared double or twin cabin, converted from Wallacea Dive "
            "Cruise's published per-trip pricing on fixed-itinerary departures. Full private charter of the "
            "vessel is available on request, with group discounts from 8 guests; no solo supplement applies if "
            "you agree to share a cabin.",
            "Harga per tamu, per malam, dalam kabin double atau twin berbagi, dikonversi dari harga per-trip "
            "yang dipublikasikan Wallacea Dive Cruise untuk keberangkatan dengan itinerary tetap. Private "
            "charter penuh atas kapal tersedia berdasarkan permintaan, dengan diskon grup mulai dari 8 tamu; "
            "tidak ada tambahan biaya solo jika bersedia berbagi kabin."),
        "inclusions": [
            L("Airport-boat transfers from/to the nearest airport", "Transfer bandara-kapal dari/ke bandara terdekat"),
            L("Accommodation in a double cabin or shared twin cabin", "Akomodasi di kabin double atau kabin twin berbagi"),
            L("All meals & snacks, drinking water, soft drinks and hot drinks",
              "Semua makanan & snack, air minum, minuman ringan, dan minuman hangat"),
            L("All guided dives (1 guide per 4 divers maximum)", "Semua dive dengan pemandu (maks. 1 pemandu per 4 penyelam)"),
            L("Aluminum tanks (12 litres), weights and belts", "Tabung aluminium (12 liter), beban, dan sabuk"),
            L("Nitrox", "Nitrox"),
            L("Unlimited Starlink internet onboard", "Internet Starlink tanpa batas di kapal"),
        ],
        "exclusions": [
            L("International and domestic flights", "Penerbangan internasional dan domestik"),
            L("Alcoholic beverages (you may bring your own)", "Minuman beralkohol (boleh membawa sendiri)"),
            L("Diving equipment rental", "Sewa peralatan diving"),
            L("100 cf (15 litres) tank", "Tabung 100 cf (15 liter)"),
            L("Park and port fees", "Biaya taman nasional dan pelabuhan"),
            L("Crew gratuities", "Tip kru"),
            L("Massage", "Pijat"),
        ],
        "faq": [
            (L("What type of boat is Ambai?", "Apa jenis kapal Ambai?"),
             L("Ambai is a 32-metre liveaboard built specifically for diving from ironwood and other tropical "
               "hardwood, in operation since July 2012.",
               "Ambai adalah kapal liveaboard sepanjang 32 meter yang dibangun khusus untuk diving dari kayu "
               "besi dan kayu keras tropis lainnya, beroperasi sejak Juli 2012.")),
            (L("How many guests and cabins does Ambai have?", "Berapa jumlah tamu dan kabin di Ambai?"),
             L("Ambai accommodates 16 guests in 8 boutique cabins — 2 Sea View cabins on the upper deck and 6 "
               "lower-deck cabins in double, double-plus-single or twin configuration — all with individually "
               "controlled air conditioning and en-suite bathrooms with hot water.",
               "Ambai menampung 16 tamu di 8 kabin butik — 2 kabin Sea View di dek atas dan 6 kabin dek bawah "
               "dengan konfigurasi double, double-plus-single, atau twin — semuanya dilengkapi AC yang dapat "
               "diatur sendiri dan kamar mandi en-suite dengan air panas.")),
            (L("Can I charter the whole boat privately?", "Bisakah saya mencarter seluruh kapal secara privat?"),
             L("Yes, full private charter is possible for clubs, families or photography groups, with group "
               "discounts available from 8 guests.",
               "Ya, private charter penuh dimungkinkan untuk klub, keluarga, atau grup fotografi, dengan diskon "
               "grup tersedia mulai dari 8 tamu.")),
            (L("Do solo travelers pay a supplement?", "Apakah traveler solo dikenakan biaya tambahan?"),
             L("No supplement applies if you agree to share a cabin; cabins are assigned based on gender.",
               "Tidak ada biaya tambahan jika bersedia berbagi kabin; kabin ditentukan berdasarkan gender.")),
            (L("What destinations does Ambai cruise?", "Destinasi apa saja yang disinggahi Ambai?"),
             L("Ambai runs liveaboard dive cruises through Halmahera (around 9 nights, departing Ternate) and "
               "Raja Ampat (around 12 nights, departing Sorong).",
               "Ambai menjalankan cruise liveaboard diving melintasi Halmahera (sekitar 9 malam, berangkat dari "
               "Ternate) dan Raja Ampat (sekitar 12 malam, berangkat dari Sorong).")),
            (L("What is included in the diving?", "Apa saja yang termasuk dalam diving?"),
             L("All guided dives are included, with a maximum of 1 guide per 4 divers, aluminum 12-litre tanks, "
               "weights, belts and Nitrox for certified Nitrox divers.",
               "Semua dive dengan pemandu sudah termasuk, dengan maksimal 1 pemandu per 4 penyelam, tabung "
               "aluminium 12 liter, beban, sabuk, dan Nitrox untuk penyelam bersertifikat Nitrox.")),
            (L("Is there a minimum age to join?", "Apakah ada batas usia minimum untuk ikut?"),
             L("Guests under 16 years old are welcome on a case-by-case basis — contact us to discuss.",
               "Tamu di bawah 16 tahun dapat bergabung berdasarkan persetujuan kasus per kasus — hubungi kami "
               "untuk mendiskusikannya.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "gallery": ["vessel-underway", "dinghy-archipelago", "landscape-view", "seascape-view",
                    "dive-preparation", "restaurant", "outdoor-lounge", "kayaking", "the-chefs",
                    "evening-beach"],
    },
    "jakare": {
        "destination": L("Komodo, Raja Ampat, Alor, Banda Sea & Halmahera", "Komodo, Raja Ampat, Alor, Laut Banda & Halmahera"),
        "depart": L("Departs Labuan Bajo or Sorong", "Berangkat dari Labuan Bajo atau Sorong"),
        "about": L(
            "Built in Tanah Beru, South Sulawesi between 2015 and 2017, the two-masted schooner Jakaré carries up "
            "to 12 guests across 5 boutique cabins, all air-conditioned with private en-suite bathrooms. Spacious "
            "common areas — a large solarium, a dedicated diving area, a yoga deck, a dining room and a lounge with "
            "bean bags — make her perfectly suited to small groups or families with children, while a private rear "
            "deck allows bathing directly from the boat. Jakaré operates as a fully-fledged onboard dive center, "
            "with a bilingual instructor leading flexible, guest-tailored dives across Indonesia's most remarkable "
            "waters.",
            "Dibangun di Tanah Beru, Sulawesi Selatan antara 2015 dan 2017, kapal schooner bertiang dua Jakaré "
            "membawa hingga 12 tamu di 5 kabin butik, semuanya ber-AC dengan kamar mandi en-suite pribadi. Area "
            "bersama yang luas — solarium besar, area diving khusus, dek yoga, ruang makan, dan lounge dengan bean "
            "bag — membuatnya sangat cocok untuk grup kecil atau keluarga dengan anak-anak, sementara dek belakang "
            "pribadi memungkinkan mandi langsung dari kapal. Jakaré beroperasi sebagai dive center lengkap, dengan "
            "instruktur dwibahasa yang memandu penyelaman fleksibel sesuai keinginan tamu di perairan terbaik "
            "Indonesia."),
        "facilities_short": L(
            "Onboard, guests find a large sun deck for yoga and sunrise or sunset views, a dedicated front dive "
            "deck, a naturally ventilated dining and lounge area with 360° views, and a reading nook with bean "
            "bags. The dive center carries two high-pressure compressors, Aqualung dive and snorkeling gear, TEK "
            "and rental equipment, and Nitrox for certified divers, alongside 2 dinghies, 2 kayaks, a SUP and a "
            "wakeboard, with Starlink internet onboard.",
            "Di kapal, tamu akan menemukan sun deck luas untuk yoga dan menikmati matahari terbit atau terbenam, "
            "dive deck khusus di depan, area makan dan lounge berventilasi alami dengan pemandangan 360°, serta "
            "sudut membaca dengan bean bag. Dive center dilengkapi dua kompresor bertekanan tinggi, peralatan "
            "diving dan snorkeling Aqualung, peralatan TEK dan sewa, serta Nitrox untuk penyelam bersertifikat, "
            "bersama 2 dinghy, 2 kayak, 1 SUP dan wakeboard, dengan internet Starlink di kapal."),
        "cabins": [
            {"photos": ["cabin-standard-1"],
             "name": L("Standard Cabin (Anthias & Banggai)", "Kabin Standard (Anthias & Banggai)"), "count": 2,
             "features": [L("Single Bed 120cm + Single Bed 85cm", "Ranjang Single 120cm + Ranjang Single 85cm"),
                          L("Air Conditioning", "AC"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Ample Storage Space", "Ruang Penyimpanan Luas")]},
            {"photos": ["cabin-premium-1", "cabin-premium-2", "cabin-premium-3"],
             "name": L("Premium Central Cabin (Lotus & Orchid)", "Kabin Premium Central (Lotus & Orchid)"), "count": 2,
             "features": [L("Double Bed 140cm + Single Bed 80cm", "Ranjang Double 140cm + Ranjang Single 80cm"),
                          L("Air Conditioning", "AC"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite"),
                          L("Ample Storage Space", "Ruang Penyimpanan Luas")]},
            {"photos": ["cabin-aft-1"],
             "name": L("Premium Aft Cabin (Dewi Sri)", "Kabin Premium Aft (Dewi Sri)"), "count": 1,
             "features": [L("Double Bed 150cm", "Ranjang Double 150cm"),
                          L("Private Wooden Deck with Direct Water Access", "Dek Kayu Pribadi dengan Akses Langsung ke Air"),
                          L("Air Conditioning", "AC"),
                          L("En-Suite Bathroom", "Kamar Mandi En-Suite")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Two-Masted Schooner", "Schooner Bertiang Dua")),
            (L("Dimension", "Dimensi"), "30 m x 7.5 m"),
            (L("Cruising Speed", "Kecepatan Jelajah"), L("6 to 8 knots", "6 hingga 8 knot")),
            (L("Crew", "Kru"), "13"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter or Shared Voyage", "Private Charter atau Shared Voyage")),
        ],
        "seasons": [
            (L("Komodo", "Komodo"), "", "USD 4,900", 0),
            (L("Raja Ampat", "Raja Ampat"), "", "USD 5,500", 0),
        ],
        "charter_notes": [
            (L("Private Charter Capacity", "Kapasitas Private Charter"), L("Up to 10 Guests (12 with Additional Passengers)", "Hingga 10 Tamu (12 dengan Tamu Tambahan)")),
            (L("Additional Passengers (up to 2)", "Tamu Tambahan (hingga 2)"), "USD 250 / night / person"),
        ],
        "shared_cabins": [
            (L("Standard Cabin (Anthias & Banggai)", "Kabin Standard (Anthias & Banggai)"), "USD 500"),
            (L("Premium Cabin (Lotus, Orchid & Dewi Sri)", "Kabin Premium (Lotus, Orchid & Dewi Sri)"), "USD 580"),
        ],
        "faq": [
            (L("What type of boat is Jakaré?", "Apa jenis kapal Jakaré?"),
             L("Jakaré is a 30-metre two-masted wooden schooner built in Tanah Beru, South Sulawesi between 2015 "
               "and 2017, offering high-end air-conditioned cabins and spacious common areas.",
               "Jakaré adalah schooner kayu bertiang dua sepanjang 30 meter yang dibangun di Tanah Beru, Sulawesi "
               "Selatan antara 2015 dan 2017, menawarkan kabin ber-AC kelas atas dan area bersama yang luas.")),
            (L("How many guests and cabins does Jakaré have?", "Berapa jumlah tamu dan kabin di Jakaré?"),
             L("Jakaré has 5 cabins: 2 Standard cabins (Anthias & Banggai), 2 Premium Central cabins (Lotus & "
               "Orchid) and 1 Premium Aft cabin (Dewi Sri), accommodating up to 10-12 guests on Private Charter.",
               "Jakaré memiliki 5 kabin: 2 kabin Standard (Anthias & Banggai), 2 kabin Premium Central (Lotus & "
               "Orchid) dan 1 kabin Premium Aft (Dewi Sri), menampung hingga 10-12 tamu pada Private Charter.")),
            (L("Can I book Jakaré for a private charter?", "Bisakah saya memesan Jakaré untuk private charter?"),
             L("Yes, Jakaré is available as a Private Charter with a personalized itinerary for up to 10 guests "
               "(12 with 2 additional passengers), or as individual cabin bookings on a Shared Voyage.",
               "Ya, Jakaré tersedia sebagai Private Charter dengan itinerary yang dipersonalisasi untuk hingga 10 "
               "tamu (12 dengan 2 tamu tambahan), atau sebagai pemesanan kabin individual pada Shared Voyage.")),
            (L("What is the Dewi Sri cabin?", "Apa itu kabin Dewi Sri?"),
             L("Dewi Sri is Jakaré's most exclusive cabin, a premium aft cabin with a 150cm double bed and a "
               "unique wooden deck providing direct access to the turquoise waters.",
               "Dewi Sri adalah kabin paling eksklusif di Jakaré, kabin premium aft dengan ranjang double 150cm "
               "dan dek kayu unik yang memberikan akses langsung ke perairan toska.")),
            (L("What destinations does Jakaré cruise?", "Destinasi apa saja yang disinggahi Jakaré?"),
             L("Jakaré cruises across Komodo National Park, Raja Ampat, Alor, the Banda Sea and Halmahera, among "
               "Indonesia's most celebrated diving regions.",
               "Jakaré berlayar melintasi Taman Nasional Komodo, Raja Ampat, Alor, Laut Banda dan Halmahera, di "
               "antara wilayah diving paling terkenal di Indonesia.")),
            (L("What diving support is onboard?", "Dukungan diving apa yang tersedia di kapal?"),
             L("Jakaré operates as a fully-fledged dive center with a bilingual French- and English-speaking "
               "instructor, two high-pressure compressors, Aqualung gear, TEK and rental equipment, and Nitrox "
               "for certified divers, typically running three flexible dives a day.",
               "Jakaré beroperasi sebagai dive center lengkap dengan instruktur dwibahasa Prancis dan Inggris, "
               "dua kompresor bertekanan tinggi, peralatan Aqualung, peralatan TEK dan sewa, serta Nitrox untuk "
               "penyelam bersertifikat, umumnya menjalankan tiga dive fleksibel per hari.")),
            (L("What other activities are available onboard?", "Aktivitas lain apa yang tersedia di kapal?"),
             L("Beyond diving, guests can enjoy yoga on the sun deck, kayaking, paddleboarding, wakeboarding, and "
               "bathing directly from the private rear deck.",
               "Selain diving, tamu dapat menikmati yoga di sun deck, kayak, paddleboard, wakeboard, dan mandi "
               "langsung dari dek belakang pribadi.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "gallery": ["vessel-anchor-sunset", "vessel-aerial-deck", "lounge-dining", "sun-deck",
                    "remote-island", "padar-island", "kayaking", "snorkeling", "sunset"],
    },
    "ikan-kayu": {
        "crew": "9",
        "destination": L("Komodo National Park & East Sumbawa", "Taman Nasional Komodo & Sumbawa Timur"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "A traditional phinisi-style yacht hand-built in Indonesia, Ikan Kayu carries up to 12 guests across "
            "five guest cabins plus one additional cabin, each with ocean views, air-conditioning and a private "
            "en-suite bathroom. She cruises around the magnificent Komodo National Park and East Sumbawa's "
            "tropical shores, including the deserted island of Gili Banta, where pristine beaches and vibrant "
            "coral reefs await on a private charter with friends and family.",
            "Phinisi tradisional yang dibuat secara handmade di Indonesia, Ikan Kayu membawa hingga 12 tamu di "
            "lima kabin tamu ditambah satu kabin tambahan, masing-masing dengan pemandangan laut, AC, dan kamar "
            "mandi en-suite pribadi. Kapal ini berlayar mengelilingi Taman Nasional Komodo dan pesisir tropis "
            "Sumbawa Timur yang megah, termasuk pulau terpencil Gili Banta, tempat pantai yang masih asli dan "
            "terumbu karang yang hidup menanti dalam private charter bersama teman dan keluarga."),
        "facilities_short": L(
            "Onboard, guests find a cinema, music equipment on request, and a dedicated grass-lawn sundeck at "
            "the bow with panoramic island views. Water toys include paddleboards, kayaks, a banana boat and a "
            "wakeboard, alongside a 5.5m speedboat tender (85hp), snorkeling equipment and diving equipment "
            "available on request. Free WiFi is available throughout the cruise.",
            "Di kapal, tamu akan menemukan bioskop, peralatan musik atas permintaan, dan sundeck rumput di "
            "haluan dengan pemandangan pulau yang panoramik. Wahana air termasuk paddleboard, kayak, banana "
            "boat dan wakeboard, bersama speedboat tender 5.5m (85hp), peralatan snorkeling, dan peralatan "
            "diving atas permintaan. WiFi gratis tersedia sepanjang pelayaran."),
        "cabins": [
            {"photos": ["cabin-double-upper-1", "cabin-double-upper-2", "cabin-double-upper-3"],
             "name": L("Double Cabin (Upper Deck)", "Kabin Double (Upper Deck)"), "count": 1,
             "features": [L("Double Bed", "Ranjang Double"),
                          L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"),
                          L("Private En-Suite Bathroom", "Kamar Mandi En-Suite Pribadi"),
                          L("Hair Dryer", "Hair Dryer")]},
            {"photos": ["cabin-master-1", "cabin-master-2"],
             "name": L("Master Cabin (Main Deck)", "Kabin Master (Main Deck)"), "count": 1,
             "features": [L("Double Bed", "Ranjang Double"),
                          L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"),
                          L("Private En-Suite Bathroom", "Kamar Mandi En-Suite Pribadi"),
                          L("Hair Dryer", "Hair Dryer")]},
            {"photos": ["cabin-double-main-1", "cabin-double-main-2", "cabin-double-main-3"],
             "name": L("Double Cabins (Main Deck)", "Kabin Double (Main Deck)"), "count": 3,
             "features": [L("Double Bed", "Ranjang Double"),
                          L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"),
                          L("Private En-Suite Bathroom", "Kamar Mandi En-Suite Pribadi"),
                          L("Hair Dryer", "Hair Dryer")]},
            {"photos": ["cabin-twin-1"],
             "name": L("Twin Cabin (Lower Deck)", "Kabin Twin (Lower Deck)"), "count": 1,
             "features": [L("Twin Beds", "Ranjang Twin"),
                          L("Air Conditioning", "AC"),
                          L("Private En-Suite Bathroom", "Kamar Mandi En-Suite Pribadi"),
                          L("Hair Dryer", "Hair Dryer")]},
        ],
        "specs": [
            (L("Model", "Model"), L("Phinisi-Style Yacht", "Yacht Bergaya Phinisi")),
            (L("Dimension", "Dimensi"), "32 m"),
            (L("Cruising Speed", "Kecepatan Jelajah"), L("7 knots", "7 knot")),
            (L("Maximum Speed", "Kecepatan Maksimum"), L("10 knots", "10 knot")),
            (L("Tender", "Tender"), L("5.5 m Speedboat (85 HP)", "Speedboat 5.5 m (85 HP)")),
            (L("WiFi", "WiFi"), L("Available for Free", "Tersedia Gratis")),
            (L("Crew", "Kru"), "9"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter Only", "Hanya Private Charter")),
        ],
        "seasons": [
            (L("Komodo National Park & East Sumbawa", "Taman Nasional Komodo & Sumbawa Timur"), "", "USD 4,450", 3),
        ],
        "charter_notes": [
            (L("Charter Capacity", "Kapasitas Charter"),
             L("Up to 12 Guests (10 Base + 2 Additional)", "Hingga 12 Tamu (10 Dasar + 2 Tambahan)")),
            (L("Additional Guests", "Tamu Tambahan"), "USD 300 / night / person"),
        ],
        "inclusions": [
            L("Accommodation in Five Guest Cabins Plus One Additional Cabin for up to 12 Guests",
              "Akomodasi di Lima Kabin Tamu Ditambah Satu Kabin Tambahan untuk hingga 12 Tamu"),
            L("All Meals & Snacks", "Semua Hidangan & Camilan"),
            L("Non-Alcoholic Beverages, Tea and Coffee", "Minuman Non-Alkohol, Teh dan Kopi"),
            L("Use of Snorkeling Equipment, Paddleboards and Water Toys",
              "Penggunaan Peralatan Snorkeling, Paddleboard dan Wahana Air"),
            L("Diving Package: Guide and Tank", "Paket Diving: Pemandu dan Tabung"),
            L("Return Airport/Hotel Transfers", "Transfer Bandara/Hotel Pulang-Pergi"),
            L("Fuel for Cruising and Activities", "Bahan Bakar untuk Berlayar dan Aktivitas"),
        ],
        "exclusions": [
            L("Flights and Accommodation Before and After the Cruise",
              "Penerbangan dan Akomodasi Sebelum dan Sesudah Pelayaran"),
            L("Travel Insurance", "Asuransi Perjalanan"),
            L("Alcoholic Beverages", "Minuman Beralkohol"),
            L("Diving Equipment (BCD, Regulator and Wetsuit)", "Peralatan Diving (BCD, Regulator dan Wetsuit)"),
            L("National Park Fees and Excursions (USD 30 per Person, per Day)",
              "Biaya Taman Nasional dan Ekskursi (USD 30 per Orang, per Hari)"),
            L("Crew Gratuities (Customary Around 10% of the Charter Fee, at Guest's Discretion)",
              "Gratifikasi Kru (Umumnya Sekitar 10% dari Biaya Charter, atas Kebijakan Tamu)"),
        ],
        "faq": [
            (L("What type of yacht is Ikan Kayu?", "Apa jenis yacht Ikan Kayu?"),
             L("Ikan Kayu is a 32-metre traditional phinisi-style yacht, hand-built with five guest cabins plus "
               "one additional cabin.",
               "Ikan Kayu adalah yacht tradisional bergaya phinisi sepanjang 32 meter, dibuat secara handmade "
               "dengan lima kabin tamu ditambah satu kabin tambahan.")),
            (L("How many guests and cabins does Ikan Kayu have?", "Berapa jumlah tamu dan kabin di Ikan Kayu?"),
             L("Ikan Kayu has 5 cabins plus 1 additional cabin (1 Double Cabin upper deck, 4 Double Cabins main "
               "deck, 1 Twin Cabin lower deck), accommodating a base of 10 guests and up to 12 with additional "
               "guests.",
               "Ikan Kayu memiliki 5 kabin ditambah 1 kabin tambahan (1 Kabin Double upper deck, 4 Kabin Double "
               "main deck, 1 Kabin Twin lower deck), menampung dasar 10 tamu dan hingga 12 tamu dengan tamu "
               "tambahan.")),
            (L("Where does Ikan Kayu cruise?", "Ke mana Ikan Kayu berlayar?"),
             L("Ikan Kayu cruises around Komodo National Park and East Sumbawa, visiting highlights such as "
               "Padar Island, Manta Point, Pink Beach, Komodo Island, Gili Lawa Darat and the deserted island "
               "of Gili Banta.",
               "Ikan Kayu berlayar mengelilingi Taman Nasional Komodo dan Sumbawa Timur, mengunjungi destinasi "
               "unggulan seperti Padar Island, Manta Point, Pink Beach, Komodo Island, Gili Lawa Darat, dan "
               "pulau terpencil Gili Banta.")),
            (L("What is the minimum charter duration?", "Berapa minimum durasi charter?"),
             L("Ikan Kayu requires a minimum stay of 3 nights for a Private Charter.",
               "Ikan Kayu mensyaratkan menginap minimum 3 malam untuk Private Charter.")),
            (L("What's included in the charter price?", "Apa saja yang termasuk dalam harga charter?"),
             L("The charter price includes all meals and snacks, non-alcoholic beverages, use of snorkeling "
               "equipment and water toys, a diving guide and tank, return airport/hotel transfers, and fuel for "
               "cruising and activities.",
               "Harga charter termasuk semua hidangan dan camilan, minuman non-alkohol, penggunaan peralatan "
               "snorkeling dan wahana air, pemandu dan tabung diving, transfer bandara/hotel pulang-pergi, dan "
               "bahan bakar untuk berlayar dan aktivitas.")),
            (L("Is diving available onboard?", "Apakah diving tersedia di kapal?"),
             L("Yes, a diving guide and tank are included; diving equipment (BCD, regulator and wetsuit) can be "
               "arranged on request and is charged separately.",
               "Ya, pemandu dan tabung diving sudah termasuk; peralatan diving (BCD, regulator dan wetsuit) "
               "dapat diatur atas permintaan dan dikenakan biaya terpisah.")),
            (L("What water toys and equipment are available?", "Wahana dan peralatan apa yang tersedia?"),
             L("Ikan Kayu carries paddleboards, kayaks, a banana boat, a wakeboard, a 5.5m speedboat tender "
               "(85hp), snorkeling equipment, a cinema and fishing gear.",
               "Ikan Kayu membawa paddleboard, kayak, banana boat, wakeboard, speedboat tender 5.5m (85hp), "
               "peralatan snorkeling, bioskop dan peralatan memancing.")),
            (L("What are the check-in and check-out times?", "Jam berapa check-in dan check-out?"),
             L("Check-in starts from 10:00 AM and check-out is latest at 12:00 PM.",
               "Check-in mulai pukul 10:00 dan check-out paling lambat pukul 12:00.")),
        ],
        "gallery": ["vessel-aerial-solo", "vessel-aerial-bay", "deck-dining", "bow-lounge",
                    "blue-lounge", "grass-deck", "corridor"],
    },
    "catnazse": {
        "destination": L("Komodo National Park", "Taman Nasional Komodo"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Catnazse is a 34.4-metre handcrafted wooden phinisi liveaboard sailing Komodo National Park from "
            "Labuan Bajo, operated by Komodo Luxury (PT Komodo Bahari Nusantara), part of Juara Holding Group. "
            "She has eight en-suite cabins across three decks for up to eighteen guests, and runs both published "
            "3D2N open-trip departures sold by the cabin and private charters of any length, from a day trip to "
            "12D11N, sold by the whole boat.",
            "Catnazse adalah phinisi kayu buatan tangan sepanjang 34.4 meter yang berlayar di Taman Nasional "
            "Komodo dari Labuan Bajo, dioperasikan oleh Komodo Luxury (PT Komodo Bahari Nusantara), bagian dari "
            "Juara Holding Group. Kapal ini memiliki delapan kabin en-suite di tiga dek untuk hingga delapan "
            "belas tamu, dan menjalankan baik keberangkatan open-trip 3D2N terjadwal yang dijual per kabin "
            "maupun private charter dengan durasi berapa pun, dari day trip hingga 12D11N, dijual per kapal."),
        "facilities_short": L(
            "Relax in spacious cabins, dine with panoramic ocean views on the open deck or in the air-conditioned "
            "indoor dining room, and discover hidden beaches aboard one of the finest phinisi in the region. "
            "Every charter and open-trip booking comes with premium photo and video documentation using drone, "
            "GoPro and mirrorless cameras (raw footage only), a guide, snorkeling gear and life vests.",
            "Bersantai di kabin yang luas, bersantap dengan pemandangan laut panoramik di dek terbuka atau di "
            "ruang makan indoor ber-AC, dan jelajahi pantai-pantai tersembunyi di salah satu phinisi terbaik di "
            "kawasan ini. Setiap pemesanan charter dan open-trip sudah termasuk dokumentasi foto dan video "
            "premium menggunakan drone, GoPro dan kamera mirrorless (raw footage saja), pemandu, peralatan "
            "snorkeling dan life vest."),
        "cabins": [
            {"photos": ["cabin-santalum-1", "cabin-santalum-2", "cabin-santalum-3"],
             "name": L("Santalum Suite (Upper Deck)", "Suite Santalum (Upper Deck)"), "count": 2,
             "features": [L("King Size Bed", "Ranjang King"),
                          L("Sea View", "Pemandangan Laut"),
                          L("Private Balcony & Bathtub", "Balkon Pribadi & Bathtub"),
                          L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-grandis-1", "cabin-grandis-2"],
             "name": L("Grandis Cabin (Main Deck)", "Kabin Grandis (Main Deck)"), "count": 2,
             "features": [L("Queen Size Bed", "Ranjang Queen"),
                          L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-cafasa-1", "cabin-cafasa-2"],
             "name": L("Cafasa Cabin (Main Deck)", "Kabin Cafasa (Main Deck)"), "count": 2,
             "features": [L("Queen Size Bed", "Ranjang Queen"),
                          L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-family-1", "cabin-family-2"],
             "name": L("Grandis Family Cabin (Lower Deck)", "Kabin Keluarga Grandis (Lower Deck)"), "count": 2,
             "features": [L("Queen Bed + Bunk Beds", "Ranjang Queen + Ranjang Bunk"),
                          L("Up to 4 Guests", "Hingga 4 Tamu"),
                          L("Porthole View", "Pemandangan Porthole"),
                          L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
        ],
        "price_unit": "package",
        "specs": [
            (L("Model", "Model"), L("Traditional Wooden Phinisi", "Phinisi Kayu Tradisional")),
            (L("Dimension", "Dimensi"), "34.4 m x 6.3 m"),
            (L("Engine", "Mesin"), "Mitsubishi 8DC11 340HP"),
            (L("Crew", "Kru"), "9"),
            (L("Charter Type", "Tipe Charter"), L("Private Charter & Sharing Voyage", "Charter Pribadi & Sharing Voyage")),
        ],
        "seasons": [
            (L("Private Charter (2026)", "Charter Pribadi (2026)"), L("2D1N, 1-12 Guests", "2D1N, 1-12 Tamu"), "USD 5,900", 0),
        ],
        "charter_notes": [
            (L("Sharing Voyage (2026), min. 3D2N", "Sharing Voyage (2026), min. 3D2N"), L("From USD 430", "Mulai USD 430")),
            (L("Private Charter (2027), 2D1N, 1-12 Guests", "Charter Pribadi (2027), 2D1N, 1-12 Tamu"), L("From USD 6,400", "Mulai USD 6,400")),
            (L("Sharing Voyage (2027), min. 3D2N", "Sharing Voyage (2027), min. 3D2N"), L("From USD 460", "Mulai USD 460")),
        ],
        "inclusions": [
            L("Stay on the Boat During the Trip", "Menginap di Kapal Selama Perjalanan"),
            L("Premium Documentation with Drone, GoPro and Mirrorless (Raw Footage Only)",
              "Dokumentasi Premium dengan Drone, GoPro dan Mirrorless (Raw Footage Saja)"),
            L("Meals During the Trip", "Hidangan Selama Perjalanan"),
            L("Mineral Water, Coffee and Tea", "Air Mineral, Kopi dan Teh"),
            L("Guide", "Pemandu"),
            L("Snorkeling Gear", "Peralatan Snorkeling"),
            L("Life Vest", "Life Vest"),
            L("Pick-Up and Drop-Off (Hotel/Airport to Meeting Point, Labuan Bajo Mainland Area)",
              "Transfer Jemput dan Antar (Hotel/Bandara ke Titik Temu, Area Daratan Labuan Bajo)"),
        ],
        "exclusions_private": [
            L("Crew Gratuities", "Gratifikasi Kru"),
            L("Flight Ticket", "Tiket Pesawat"),
            L("Alcoholic and Non-Alcoholic Drinks", "Minuman Beralkohol dan Non-Alkohol"),
            L("Personal Snacks", "Camilan Pribadi"),
            L("Komodo National Park Fee (Subject to Change Based on Prevailing Government Regulations)",
              "Biaya Taman Nasional Komodo (Dapat Berubah Sesuai Peraturan Pemerintah yang Berlaku)"),
            L("Park Drone Permit (Not Mandatory, Request 7 Days Before Trip; Estimated USD 135)",
              "Izin Drone Taman Nasional (Tidak Wajib, Ajukan 7 Hari Sebelum Perjalanan; Estimasi USD 135)"),
        ],
        "exclusions_sharing": [
            L("Crew Gratuities", "Gratifikasi Kru"),
            L("Flight Ticket", "Tiket Pesawat"),
            L("Alcoholic and Non-Alcoholic Drinks", "Minuman Beralkohol dan Non-Alkohol"),
            L("Personal Snacks", "Camilan Pribadi"),
            L("Komodo National Park Fee (Estimated USD 25 Indonesian Citizen / USD 50 Foreigner)",
              "Biaya Taman Nasional Komodo (Estimasi USD 25 WNI / USD 50 WNA)"),
            L("Park Drone Permit (Not Mandatory, Request 7 Days Before Trip; Estimated USD 135)",
              "Izin Drone Taman Nasional (Tidak Wajib, Ajukan 7 Hari Sebelum Perjalanan; Estimasi USD 135)"),
        ],
        "faq": [
            (L("What type of yacht is Catnazse?", "Apa jenis yacht Catnazse?"),
             L("Catnazse is a 34.4-metre traditional wooden phinisi with eight cabins for up to 18 guests, owned "
               "and operated by Komodo Luxury (PT Komodo Bahari Nusantara), part of Juara Holding Group.",
               "Catnazse adalah phinisi kayu tradisional sepanjang 34.4 meter dengan delapan kabin untuk hingga "
               "18 tamu, dimiliki dan dioperasikan oleh Komodo Luxury (PT Komodo Bahari Nusantara), bagian dari "
               "Juara Holding Group.")),
            (L("How many cabins and guests does Catnazse have?", "Berapa jumlah kabin dan tamu di Catnazse?"),
             L("Catnazse has 8 cabins across 3 decks: 2 Santalum Suites with a private balcony and bathtub, 2 "
               "Grandis cabins, 2 Cafasa cabins, and 2 Grandis Family cabins that sleep up to 4.",
               "Catnazse memiliki 8 kabin di 3 dek: 2 Suite Santalum dengan balkon pribadi dan bathtub, 2 kabin "
               "Grandis, 2 kabin Cafasa, dan 2 kabin Keluarga Grandis yang menampung hingga 4 orang.")),
            (L("What is the difference between Open Trip and Private Charter?",
               "Apa perbedaan Open Trip dan Private Charter?"),
             L("Open Trip is booked per cabin on the published 3D2N shared departure, from USD 430 per person. "
               "Private Charter is the whole boat for your own group, priced per package from 2D1N up to "
               "12D11N, from USD 5,900.",
               "Open Trip dipesan per kabin pada keberangkatan bersama 3D2N yang terjadwal, mulai USD 430 per "
               "orang. Private Charter adalah seluruh kapal untuk grup Anda sendiri, dihargai per paket dari "
               "2D1N hingga 12D11N, mulai USD 5,900.")),
            (L("Where does Catnazse sail?", "Ke mana Catnazse berlayar?"),
             L("Catnazse cruises Komodo National Park, visiting highlights such as Kelor Island, Kalong Island, "
               "Padar Island, Pink Beach, Komodo Island, Manta Point, Taka Makassar and Sebayur Island.",
               "Catnazse berlayar di Taman Nasional Komodo, mengunjungi destinasi unggulan seperti Kelor Island, "
               "Kalong Island, Padar Island, Pink Beach, Komodo Island, Manta Point, Taka Makassar dan Sebayur "
               "Island.")),
            (L("What's included in the price?", "Apa saja yang termasuk dalam harga?"),
             L("The price includes your stay on the boat, all meals, mineral water, coffee and tea, premium "
               "drone/GoPro/mirrorless documentation, a guide, snorkeling gear, life vests, and transfers within "
               "the Labuan Bajo mainland area.",
               "Harga sudah termasuk menginap di kapal, semua hidangan, air mineral, kopi dan teh, dokumentasi "
               "premium drone/GoPro/mirrorless, pemandu, peralatan snorkeling, life vest, dan transfer di area "
               "daratan Labuan Bajo.")),
            (L("Are Komodo National Park fees included?", "Apakah biaya Taman Nasional Komodo termasuk?"),
             L("No, park entrance and activity fees are billed separately at the rate in force on your travel "
               "dates. An optional drone permit (estimated USD 135) can also be requested at least 7 days before "
               "the trip.",
               "Tidak, biaya masuk dan aktivitas taman nasional ditagih terpisah sesuai tarif yang berlaku pada "
               "tanggal perjalanan Anda. Izin drone opsional (estimasi USD 135) juga dapat diajukan minimal 7 "
               "hari sebelum perjalanan.")),
            (L("When is the best time to sail with Catnazse?", "Kapan waktu terbaik berlayar dengan Catnazse?"),
             L("The operator's recommended sailing season is March to December.",
               "Musim berlayar yang direkomendasikan operator adalah Maret hingga Desember.")),
            (L("How do I get there and book?", "Bagaimana cara sampai ke sana dan memesan?"),
             L("Fly into Labuan Bajo, where pick-up is arranged between 8 and 9 a.m. on day one. Book and check "
               "availability via WhatsApp or email with the Komodo Luxury booking desk.",
               "Terbang ke Labuan Bajo, penjemputan diatur antara pukul 8 dan 9 pagi pada hari pertama. Pesan "
               "dan cek ketersediaan lewat WhatsApp atau email dengan booking desk Komodo Luxury.")),
        ],
        "gallery": ["vessel-sailing", "vessel-hull", "sun-deck", "dining-bow", "dining-indoor",
                    "komodo-dragon", "sea-turtle", "kalong-sunset"],
    },
    "malca": {
        "destination": L("Komodo National Park", "Taman Nasional Komodo"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Malca is a 30-metre VIP-class phinisi built from iron wood and teak, owned outright and crewed by "
            "Komodo Luxury, an operator founded in Labuan Bajo in 2015 and part of Juara Holding Group. She has "
            "seven en-suite cabins across six cabin types for up to 21 guests, and can be booked either by the "
            "cabin on fixed 3D2N shared departures or as a private charter of the whole boat for 2D1N to 7D6N "
            "on your own dates.",
            "Malca adalah phinisi kelas VIP sepanjang 30 meter yang dibangun dari kayu besi dan jati, dimiliki "
            "dan dikru sepenuhnya oleh Komodo Luxury, operator yang didirikan di Labuan Bajo pada tahun 2015 dan "
            "bagian dari Juara Holding Group. Ia memiliki tujuh kabin en-suite dalam enam tipe kabin untuk "
            "hingga 21 tamu, dan dapat dipesan per kabin pada keberangkatan bersama 3D2N terjadwal, atau sebagai "
            "charter pribadi seluruh kapal selama 2D1N hingga 7D6N sesuai tanggal Anda sendiri."),
        "facilities_short": L(
            "Between anchorages, guests find a jacuzzi open to the ocean on the upper deck, a sunroof deck "
            "looking out over the bow, a shaded relax area, and an indoor lounge with panoramic windows for "
            "dining on windy afternoons. Every booking includes raw drone and camera documentation of the trip.",
            "Di antara titik labuh, tamu menikmati jacuzzi yang menghadap langsung ke laut di dek atas, dek "
            "sunroof yang menghadap haluan, area relaksasi teduh, dan lounge dalam dengan jendela panorama "
            "untuk bersantap di sore yang berangin. Setiap pemesanan sudah termasuk dokumentasi drone dan "
            "kamera mentah dari perjalanan."),
        "cabins": [
            {"photos": ["cabin-master-1"],
             "name": L("Master Ocean View", "Master Ocean View"), "count": 1,
             "features": [L("Double Bed", "Kasur Double"), L("Private Balcony", "Balkon Pribadi"),
                          L("Sleeps up to 4", "Hingga 4 Orang"), L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-deluxe-1"],
             "name": L("Deluxe Ocean View", "Deluxe Ocean View"), "count": 1,
             "features": [L("Double Bed", "Kasur Double"), L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-superior-1"],
             "name": L("Superior Ocean View", "Superior Ocean View"), "count": 1,
             "features": [L("Double Bed", "Kasur Double"), L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-double-1"],
             "name": L("Double Room", "Double Room"), "count": 2,
             "features": [L("Double Bed", "Kasur Double"), L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-quad-1"],
             "name": L("Quad Room Ocean View", "Quad Room Ocean View"), "count": 1,
             "features": [L("Double Bunk Bed", "Kasur Susun Double"), L("Sleeps up to 4", "Hingga 4 Orang"),
                          L("Sea View", "Pemandangan Laut"), L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-triple-1"],
             "name": L("Triple Room", "Triple Room"), "count": 1,
             "features": [L("Single Bunk Beds", "Kasur Susun Single"), L("Sleeps up to 3", "Hingga 3 Orang"),
                          L("Air Conditioning", "AC"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
        ],
        "price_unit": "package",
        "specs": [
            (L("Model", "Model"), L("Traditional Wooden Phinisi", "Phinisi Kayu Tradisional")),
            (L("Dimension", "Dimensi"), "30 m x 5,1 m"),
            (L("Engine", "Mesin"), "Mitsubishi 8DC11 340HP"),
            (L("Crew", "Kru"), L("Professional In-House Crew", "Kru Profesional In-House")),
            (L("Charter Type", "Tipe Charter"), L("Private Charter & Sharing Voyage", "Charter Pribadi & Sharing Voyage")),
        ],
        "seasons": [
            (L("Private Charter (2026)", "Charter Pribadi (2026)"), L("2D1N, 1-12 Guests", "2D1N, 1-12 Tamu"), "USD 5,300", 0),
        ],
        "charter_notes": [
            (L("Sharing Voyage (2026), min. 3D2N", "Sharing Voyage (2026), min. 3D2N"), L("From USD 300", "Mulai USD 300")),
            (L("Private Charter (2027), 2D1N, 1-12 Guests", "Charter Pribadi (2027), 2D1N, 1-12 Tamu"), L("From USD 5,300", "Mulai USD 5,300")),
            (L("Sharing Voyage (2027), min. 3D2N", "Sharing Voyage (2027), min. 3D2N"), L("From USD 300", "Mulai USD 300")),
        ],
        "inclusions": [
            L("Stay on the Boat During the Trip", "Menginap di Kapal Selama Perjalanan"),
            L("Premium Documentation with Drone, GoPro and Mirrorless (Raw Footage Only)",
              "Dokumentasi Premium dengan Drone, GoPro dan Mirrorless (Raw Footage Saja)"),
            L("Meals During the Trip", "Hidangan Selama Perjalanan"),
            L("Mineral Water, Coffee and Tea", "Air Mineral, Kopi dan Teh"),
            L("Guide", "Pemandu"),
            L("Snorkeling Gear", "Peralatan Snorkeling"),
            L("Life Vest", "Life Vest"),
            L("Pick-Up and Drop-Off (Hotel/Airport to Meeting Point, Labuan Bajo Mainland Area)",
              "Transfer Jemput dan Antar (Hotel/Bandara ke Titik Temu, Area Daratan Labuan Bajo)"),
        ],
        "exclusions_private": [
            L("Crew Gratuities", "Gratifikasi Kru"),
            L("Flight Ticket", "Tiket Pesawat"),
            L("Alcoholic and Non-Alcoholic Drinks", "Minuman Beralkohol dan Non-Alkohol"),
            L("Personal Snacks", "Camilan Pribadi"),
            L("Komodo National Park Fee (Subject to Change Based on Prevailing Government Regulations)",
              "Biaya Taman Nasional Komodo (Dapat Berubah Sesuai Peraturan Pemerintah yang Berlaku)"),
            L("Park Drone Permit (Not Mandatory, Request 7 Days Before Trip; Estimated USD 135)",
              "Izin Drone Taman Nasional (Tidak Wajib, Ajukan 7 Hari Sebelum Perjalanan; Estimasi USD 135)"),
        ],
        "exclusions_sharing": [
            L("Crew Gratuities", "Gratifikasi Kru"),
            L("Flight Ticket", "Tiket Pesawat"),
            L("Alcoholic and Non-Alcoholic Drinks", "Minuman Beralkohol dan Non-Alkohol"),
            L("Personal Snacks", "Camilan Pribadi"),
            L("Komodo National Park Fee (Estimated USD 25 Indonesian Citizen / USD 50 Foreigner)",
              "Biaya Taman Nasional Komodo (Estimasi USD 25 WNI / USD 50 WNA)"),
            L("Park Drone Permit (Not Mandatory, Request 7 Days Before Trip; Estimated USD 135)",
              "Izin Drone Taman Nasional (Tidak Wajib, Ajukan 7 Hari Sebelum Perjalanan; Estimasi USD 135)"),
        ],
        "faq": [
            (L("What type of yacht is Malca?", "Apa jenis yacht Malca?"),
             L("Malca is a 30-metre VIP-class phinisi built from iron wood and teak, with seven en-suite cabins "
               "for up to 21 guests.",
               "Malca adalah phinisi kelas VIP sepanjang 30 meter yang dibangun dari kayu besi dan jati, dengan "
               "tujuh kabin en-suite untuk hingga 21 tamu.")),
            (L("Who owns and runs Malca?", "Siapa pemilik dan operator Malca?"),
             L("Komodo Luxury, an operator founded in Labuan Bajo in 2015 and part of Juara Holding Group. It "
               "owns the phinisi outright and runs it with its own crew and maintenance team.",
               "Komodo Luxury, operator yang didirikan di Labuan Bajo pada tahun 2015 dan bagian dari Juara "
               "Holding Group. Mereka memiliki phinisi ini sepenuhnya dan mengoperasikannya dengan kru dan tim "
               "perawatan sendiri.")),
            (L("What is the difference between Open Trip and Private Charter?",
               "Apa perbedaan Open Trip dan Private Charter?"),
             L("Open Trip is booked per cabin on fixed 3D2N shared departures. Private Charter books the whole "
               "boat for your own group, on your own dates, from 2D1N up to 7D6N.",
               "Open Trip dipesan per kabin pada keberangkatan bersama 3D2N yang terjadwal. Private Charter "
               "memesan seluruh kapal untuk grup Anda sendiri, pada tanggal Anda sendiri, dari 2D1N hingga "
               "7D6N.")),
            (L("What does a private charter cost?", "Berapa biaya charter pribadi?"),
             L("From USD 5,300 to USD 20,100 for the whole vessel, depending on voyage length and party size. A "
               "higher tier applies from 13 guests, with a further per-guest surcharge above 18.",
               "Mulai USD 5,300 hingga USD 20,100 untuk seluruh kapal, tergantung lama perjalanan dan jumlah "
               "tamu. Tarif lebih tinggi berlaku mulai 13 tamu, dengan biaya tambahan per tamu di atas 18 "
               "orang.")),
            (L("Can I book a single cabin?", "Bisakah saya memesan satu kabin saja?"),
             L("Yes, on the 3D2N shared departure only, from USD 300 per person in the Triple Room up to USD "
               "580 in the Master Ocean View.",
               "Bisa, hanya pada keberangkatan bersama 3D2N, mulai USD 300 per orang di Triple Room hingga USD "
               "580 di Master Ocean View.")),
            (L("What's included in the price?", "Apa saja yang termasuk dalam harga?"),
             L("The price includes your cabin, meals, mineral water, coffee and tea, a guide, snorkeling gear, "
               "life vests, raw drone and camera footage, and transfer from a Labuan Bajo hotel or the airport.",
               "Harga sudah termasuk kabin, hidangan, air mineral, kopi dan teh, pemandu, peralatan snorkeling, "
               "life vest, rekaman drone dan kamera mentah, serta transfer dari hotel atau bandara Labuan Bajo.")),
            (L("Are Komodo National Park fees included?", "Apakah biaya Taman Nasional Komodo termasuk?"),
             L("No, the park fee is billed separately, along with crew gratuities, flights, drinks, personal "
               "snacks, and an optional drone permit that needs seven days' notice.",
               "Tidak, biaya taman nasional ditagih terpisah, bersama gratifikasi kru, tiket pesawat, minuman, "
               "camilan pribadi, dan izin drone opsional yang memerlukan pemberitahuan tujuh hari sebelumnya.")),
            (L("How do I get there and book?", "Bagaimana cara sampai ke sana dan memesan?"),
             L("Fly into Labuan Bajo, where pick-up runs between 8 and 9 a.m. on day one. Send your dates, cabin "
               "or charter type, and guest count to the Komodo Luxury booking desk by WhatsApp or email; a "
               "deposit secures the booking and the balance is due 30 days before departure.",
               "Terbang ke Labuan Bajo, penjemputan berlangsung antara pukul 8 dan 9 pagi pada hari pertama. "
               "Kirim tanggal, tipe kabin atau charter, dan jumlah tamu ke booking desk Komodo Luxury lewat "
               "WhatsApp atau email; deposit mengamankan pemesanan dan pelunasan jatuh tempo 30 hari sebelum "
               "keberangkatan.")),
        ],
        "gallery": ["vessel-aerial-top", "vessel-islands", "bow-jacuzzi", "bow-view", "shaded-lounge",
                    "indoor-lounge"],
    },
    "naturalia": {
        "destination": L("Komodo National Park", "Taman Nasional Komodo"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Naturalia Cruise is a newly built (2026) 33.45-metre luxury phinisi, hand-built in Bulukumba, South "
            "Sulawesi, and operated by Komodo Luxury, part of Juara Holding Group. She sails from Labuan Bajo "
            "through Komodo National Park with 8 air-conditioned cabins across three decks for up to 24 guests, "
            "and can be booked either by the cabin on a shared departure or as a private charter of the whole "
            "boat for sightseeing, snorkelling or diving.",
            "Naturalia Cruise adalah phinisi mewah yang baru dibangun (2026) sepanjang 33.45 meter, dibuat "
            "dengan tangan di Bulukumba, Sulawesi Selatan, dan dioperasikan oleh Komodo Luxury, bagian dari "
            "Juara Holding Group. Ia berlayar dari Labuan Bajo melintasi Taman Nasional Komodo dengan 8 kabin "
            "ber-AC di tiga dek untuk hingga 24 tamu, dan dapat dipesan per kabin pada keberangkatan bersama "
            "atau sebagai charter pribadi seluruh kapal untuk sightseeing, snorkeling, atau diving."),
        "facilities_short": L(
            "Guests enjoy the Serenity Deck, the Panoramic Dining Deck, and a air-conditioned Cozy Dining "
            "Lounge, alongside cabins finished with private balconies, and in two cases a private jacuzzi or "
            "bathtub. A speaker and karaoke set, snorkeling gear and a paddleboard are included on every trip.",
            "Tamu menikmati Serenity Deck, Panoramic Dining Deck, dan Cozy Dining Lounge ber-AC, serta kabin "
            "dengan balkon pribadi, dan pada dua kabin tertentu dilengkapi jacuzzi atau bathtub pribadi. Speaker "
            "dan set karaoke, peralatan snorkeling dan paddleboard sudah termasuk dalam setiap perjalanan."),
        "cabins": [
            {"photos": ["cabin-azure-1", "cabin-azure-2", "cabin-azure-3"],
             "name": L("Azure (Upper Deck)", "Azure (Upper Deck)"), "count": 1,
             "features": [L("Queen Bed", "Kasur Queen"), L("Private Balcony & Bathtub", "Balkon & Bathtub Pribadi"),
                          L("Sea View", "Pemandangan Laut"), L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-coral-1", "cabin-coral-2"],
             "name": L("Coral (Upper Deck)", "Coral (Upper Deck)"), "count": 1,
             "features": [L("Queen Bed + One Single Bed", "Kasur Queen + Satu Kasur Single"),
                          L("Shared Balcony", "Balkon Berbagi"), L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-breeze-1"],
             "name": L("Breeze (Upper Deck)", "Breeze (Upper Deck)"), "count": 1,
             "features": [L("Two Queen Beds", "Dua Kasur Queen"), L("Shared Balcony", "Balkon Berbagi"),
                          L("Sea View", "Pemandangan Laut"), L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-aurea-1", "cabin-aurea-2"],
             "name": L("Aurea (Main Deck)", "Aurea (Main Deck)"), "count": 1,
             "features": [L("Two Queen Beds", "Dua Kasur Queen"),
                          L("Private Balcony with Jacuzzi", "Balkon Pribadi dengan Jacuzzi"),
                          L("Sea View", "Pemandangan Laut"), L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-sandal-1", "cabin-sandal-2"],
             "name": L("Sandal (Main Deck)", "Sandal (Main Deck)"), "count": 1,
             "features": [L("King Bed + One Single Bed", "Kasur King + Satu Kasur Single"),
                          L("Private Balcony & Bathtub", "Balkon & Bathtub Pribadi"),
                          L("Sea View", "Pemandangan Laut"), L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-tide-1", "cabin-tide-2"],
             "name": L("Tide (Lower Deck)", "Tide (Lower Deck)"), "count": 1,
             "features": [L("Double Bed + Two Single Beds", "Kasur Double + Dua Kasur Single"),
                          L("Two Private Bathrooms", "Dua Kamar Mandi Pribadi"),
                          L("Porthole View", "Pemandangan Jendela Bundar"), L("Air Conditioning", "AC")]},
            {"photos": ["cabin-lagoon-1"],
             "name": L("Lagoon 1 & 2 (Lower Deck)", "Lagoon 1 & 2 (Lower Deck)"), "count": 2,
             "features": [L("Double Bed", "Kasur Double"),
                          L("Porthole View", "Pemandangan Jendela Bundar"), L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
        ],
        "price_unit": "package",
        "specs": [
            (L("Model", "Model"), L("Luxury Phinisi", "Phinisi Mewah")),
            (L("Dimension", "Dimensi"), "33.45 m x 6 m"),
            (L("Engine", "Mesin"), "Mitsubishi 6D22 / 200 HP / 2200 RPM"),
            (L("Crew", "Kru"), L("Professional In-House Crew", "Kru Profesional In-House")),
            (L("Charter Type", "Tipe Charter"), L("Private Charter & Sharing Voyage", "Charter Pribadi & Sharing Voyage")),
        ],
        "seasons": [
            (L("Private Charter (2026)", "Charter Pribadi (2026)"), L("2D1N, 1-8 Guests", "2D1N, 1-8 Tamu"), "USD 7,400", 0),
        ],
        "charter_notes": [
            (L("Sharing Voyage (2026), min. 3D2N", "Sharing Voyage (2026), min. 3D2N"), L("From USD 400", "Mulai USD 400")),
            (L("Private Charter (2027), 2D1N, 1-8 Guests", "Charter Pribadi (2027), 2D1N, 1-8 Tamu"), L("From USD 7,600", "Mulai USD 7,600")),
            (L("Sharing Voyage (2027), min. 3D2N", "Sharing Voyage (2027), min. 3D2N"), L("From USD 450", "Mulai USD 450")),
        ],
        "inclusions": [
            L("Stay on the Boat During the Trip", "Menginap di Kapal Selama Perjalanan"),
            L("Premium Documentation with Drone, GoPro and Mirrorless (Raw Footage Only)",
              "Dokumentasi Premium dengan Drone, GoPro dan Mirrorless (Raw Footage Saja)"),
            L("Meals During the Trip", "Hidangan Selama Perjalanan"),
            L("Mineral Water, Coffee and Tea", "Air Mineral, Kopi dan Teh"),
            L("Guide", "Pemandu"),
            L("Snorkeling Gear", "Peralatan Snorkeling"),
            L("Life Vest", "Life Vest"),
            L("Pick-Up and Drop-Off (Hotel/Airport to Meeting Point, Labuan Bajo Mainland Area)",
              "Transfer Jemput dan Antar (Hotel/Bandara ke Titik Temu, Area Daratan Labuan Bajo)"),
        ],
        "exclusions_private": [
            L("Crew Gratuities", "Gratifikasi Kru"),
            L("Flight Ticket", "Tiket Pesawat"),
            L("Alcoholic and Non-Alcoholic Drinks", "Minuman Beralkohol dan Non-Alkohol"),
            L("Personal Snacks", "Camilan Pribadi"),
            L("Komodo National Park Fee (Subject to Change Based on Prevailing Government Regulations)",
              "Biaya Taman Nasional Komodo (Dapat Berubah Sesuai Peraturan Pemerintah yang Berlaku)"),
            L("Park Drone Permit (Not Mandatory, Request 7 Days Before Trip; Estimated USD 135)",
              "Izin Drone Taman Nasional (Tidak Wajib, Ajukan 7 Hari Sebelum Perjalanan; Estimasi USD 135)"),
        ],
        "exclusions_sharing": [
            L("Crew Gratuities", "Gratifikasi Kru"),
            L("Flight Ticket", "Tiket Pesawat"),
            L("Alcoholic and Non-Alcoholic Drinks", "Minuman Beralkohol dan Non-Alkohol"),
            L("Personal Snacks", "Camilan Pribadi"),
            L("Komodo National Park Fee (Estimated USD 25 Indonesian Citizen / USD 50 Foreigner)",
              "Biaya Taman Nasional Komodo (Estimasi USD 25 WNI / USD 50 WNA)"),
            L("Park Drone Permit (Not Mandatory, Request 7 Days Before Trip; Estimated USD 135)",
              "Izin Drone Taman Nasional (Tidak Wajib, Ajukan 7 Hari Sebelum Perjalanan; Estimasi USD 135)"),
        ],
        "faq": [
            (L("What is Naturalia Cruise and what makes it special?",
               "Apa itu Naturalia Cruise dan apa keistimewaannya?"),
             L("Naturalia Cruise is a newly built luxury phinisi (2026), hand-built in Bulukumba, South "
               "Sulawesi. This 33-metre traditional Indonesian sailing vessel offers premium boat charter for "
               "Komodo National Park tours, diving and island hopping, with 8 air-conditioned cabins for up to "
               "24 guests.",
               "Naturalia Cruise adalah phinisi mewah yang baru dibangun (2026), dibuat dengan tangan di "
               "Bulukumba, Sulawesi Selatan. Kapal layar tradisional Indonesia sepanjang 33 meter ini "
               "menawarkan charter kapal premium untuk tur Taman Nasional Komodo, diving, dan island hopping, "
               "dengan 8 kabin ber-AC untuk hingga 24 tamu.")),
            (L("Who operates Naturalia Cruise?", "Siapa operator Naturalia Cruise?"),
             L("Naturalia Cruise is booked through Komodo Luxury, part of Juara Holding Group.",
               "Naturalia Cruise dipesan melalui Komodo Luxury, bagian dari Juara Holding Group.")),
            (L("How many guests and cabins does Naturalia Cruise have?",
               "Berapa jumlah tamu dan kabin di Naturalia Cruise?"),
             L("Naturalia Cruise has 8 air-conditioned cabins across three decks (3 on the Upper Deck, 2 on the "
               "Main Deck, 3 on the Lower Deck) for up to 24 guests in total.",
               "Naturalia Cruise memiliki 8 kabin ber-AC di tiga dek (3 di Upper Deck, 2 di Main Deck, 3 di "
               "Lower Deck) untuk total hingga 24 tamu.")),
            (L("What is the difference between Open Trip and Private Charter?",
               "Apa perbedaan Open Trip dan Private Charter?"),
             L("Open Trip is booked per cabin on the published 3D2N shared departure. Private Charter books the "
               "whole boat for your own group, for Full Day trips up to 7D6N.",
               "Open Trip dipesan per kabin pada keberangkatan bersama 3D2N yang terjadwal. Private Charter "
               "memesan seluruh kapal untuk grup Anda sendiri, dari Full Day hingga 7D6N.")),
            (L("What destinations does Naturalia Cruise visit in Komodo National Park?",
               "Destinasi apa saja yang dikunjungi Naturalia Cruise di Taman Nasional Komodo?"),
             L("Highlights include Komodo Island, Padar Island, Pink Beach, Manta Point, Kelor Island, Taka "
               "Makassar, Kanawa Island, Batu Bolong, Siaba Island, Kalong Island, Sebayur Island and Manjarite "
               "Island.",
               "Destinasi unggulan meliputi Komodo Island, Padar Island, Pink Beach, Manta Point, Kelor Island, "
               "Taka Makassar, Kanawa Island, Batu Bolong, Siaba Island, Kalong Island, Sebayur Island dan "
               "Manjarite Island.")),
            (L("What is included in the Naturalia Cruise boat charter package?",
               "Apa saja yang termasuk dalam paket charter Naturalia Cruise?"),
             L("The package includes your stay on the boat, all meals, mineral water, coffee and tea, premium "
               "drone/GoPro/mirrorless documentation, a guide, snorkeling gear, life vests, and transfers within "
               "the Labuan Bajo mainland area. The Komodo National Park fee, flights, alcohol, personal snacks "
               "and crew gratuities are not included.",
               "Paket mencakup menginap di kapal, semua hidangan, air mineral, kopi dan teh, dokumentasi premium "
               "drone/GoPro/mirrorless, pemandu, peralatan snorkeling, life vest, dan transfer di area daratan "
               "Labuan Bajo. Biaya Taman Nasional Komodo, tiket pesawat, alkohol, camilan pribadi dan gratifikasi "
               "kru tidak termasuk.")),
            (L("How do I book Naturalia Cruise for a Komodo National Park tour?",
               "Bagaimana cara memesan Naturalia Cruise untuk tur Taman Nasional Komodo?"),
             L("Contact the booking desk via WhatsApp at +62 811-3823-875, or send your trip duration and "
               "details through the website's inquiry form. A booking requires a 30% down payment, with the "
               "balance due 7 days before departure.",
               "Hubungi booking desk lewat WhatsApp di +62 811-3823-875, atau kirim durasi perjalanan dan "
               "detail Anda lewat formulir inquiry di situs. Pemesanan memerlukan uang muka 30%, dengan "
               "pelunasan jatuh tempo 7 hari sebelum keberangkatan.")),
            (L("What is the best time to visit Komodo National Park with Naturalia Cruise?",
               "Kapan waktu terbaik mengunjungi Taman Nasional Komodo dengan Naturalia Cruise?"),
             L("The dry season from April to October offers calm seas and excellent visibility, with July and "
               "August as peak season for manta ray sightings. Naturalia Cruise also sails year-round; the wet "
               "season (November-March) brings fewer tourists and more competitive pricing.",
               "Musim kemarau dari April hingga Oktober menawarkan laut yang tenang dan visibilitas sangat "
               "baik, dengan Juli dan Agustus sebagai musim puncak untuk melihat manta ray. Naturalia Cruise "
               "juga berlayar sepanjang tahun; musim hujan (November-Maret) membawa lebih sedikit wisatawan dan "
               "harga yang lebih kompetitif.")),
        ],
        "gallery": ["vessel-sailing", "balcony-sunset", "bow-sundeck", "dining-bow", "dining-indoor",
                    "snorkeling", "paddleboard"],
    },
    "ayvara": {
        "destination": L("Komodo National Park", "Taman Nasional Komodo"),
        "depart": L("Departs Labuan Bajo", "Berangkat dari Labuan Bajo"),
        "about": L(
            "Ayvara Cruise is a VIP-class traditional wooden phinisi sailing Komodo National Park from Labuan "
            "Bajo, Flores, in service since 1 August 2025 and owned and operated by Komodo Luxury, part of "
            "Juara Holding Group. All seven cabins are above deck and sea-view, for up to 15 guests, a layout "
            "suited to private family cruising. Guests sail either on a scheduled 3D2N open trip, priced per "
            "person by cabin type, or on a private charter of the whole boat for 2D1N up to 7D6N.",
            "Ayvara Cruise adalah phinisi kayu tradisional kelas VIP yang berlayar di Taman Nasional Komodo dari "
            "Labuan Bajo, Flores, beroperasi sejak 1 Agustus 2025 dan dimiliki serta dioperasikan oleh Komodo "
            "Luxury, bagian dari Juara Holding Group. Ketujuh kabinnya berada di atas dek dengan pemandangan "
            "laut, untuk hingga 15 tamu, cocok untuk cruising keluarga pribadi. Tamu dapat berlayar dengan open "
            "trip 3D2N terjadwal, dihargai per orang sesuai tipe kabin, atau charter pribadi seluruh kapal "
            "selama 2D1N hingga 7D6N."),
        "facilities_short": L(
            "Guests have a 360-degree rooftop deck for open-sky views and stargazing, an expansive shaded "
            "sundeck for sailing legs out of the sun, and a fully equipped indoor dining area. Starlink "
            "high-speed internet runs on board throughout the trip, useful once the boat is away from mobile "
            "signal among the islands.",
            "Tamu memiliki rooftop deck 360 derajat untuk pemandangan terbuka dan melihat bintang, sundeck "
            "teduh yang luas untuk perjalanan berlayar di luar terik matahari, dan area makan dalam yang "
            "lengkap. Internet cepat Starlink berjalan di kapal sepanjang perjalanan, berguna begitu kapal jauh "
            "dari sinyal seluler di antara pulau-pulau."),
        "cabins": [
            {"photos": ["cabin-master-1", "cabin-master-2", "cabin-master-3"],
             "name": L("Master Cabin", "Master Cabin"), "count": 1,
             "features": [L("Queen Bed 160 x 200 cm + 1 Extra Bed", "Kasur Queen 160 x 200 cm + 1 Kasur Tambahan"),
                          L("Sleeps 3", "Hingga 3 Orang"), L("Private Balcony", "Balkon Pribadi"),
                          L("Sea View", "Pemandangan Laut"), L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-deluxe-1", "cabin-deluxe-2", "cabin-deluxe-3"],
             "name": L("Deluxe Cabin", "Deluxe Cabin"), "count": 2,
             "features": [L("Queen Bed 160 x 200 cm", "Kasur Queen 160 x 200 cm"), L("Sleeps 2", "Hingga 2 Orang"),
                          L("Private Balcony", "Balkon Pribadi"), L("Sea View", "Pemandangan Laut"),
                          L("Air Conditioning", "AC"), L("Private Bathroom", "Kamar Mandi Pribadi")]},
            {"photos": ["cabin-superior-1", "cabin-superior-2", "cabin-superior-3"],
             "name": L("Superior Cabin", "Superior Cabin"), "count": 4,
             "features": [L("Queen Bed 160 x 200 cm", "Kasur Queen 160 x 200 cm"), L("Sleeps 2", "Hingga 2 Orang"),
                          L("Large Panoramic Windows", "Jendela Panorama Besar"),
                          L("Sea View", "Pemandangan Laut"), L("Air Conditioning", "AC"),
                          L("Private Bathroom", "Kamar Mandi Pribadi")]},
        ],
        "price_unit": "package",
        "specs": [
            (L("Model", "Model"), L("Traditional Wooden Phinisi", "Phinisi Kayu Tradisional")),
            (L("Dimension", "Dimensi"), "25 m"),
            (L("Engine", "Mesin"), "Mitsubishi 6D14, 160 PK"),
            (L("Crew", "Kru"), L("Professional In-House Crew", "Kru Profesional In-House")),
            (L("Charter Type", "Tipe Charter"), L("Private Charter & Sharing Voyage", "Charter Pribadi & Sharing Voyage")),
        ],
        "seasons": [
            (L("Private Charter (2027)", "Charter Pribadi (2027)"), L("2D1N, 1-8 Guests", "2D1N, 1-8 Tamu"), "USD 5,500", 0),
        ],
        "charter_notes": [
            (L("Sharing Voyage (2027), min. 3D2N", "Sharing Voyage (2027), min. 3D2N"), L("From USD 450", "Mulai USD 450")),
        ],
        "inclusions": [
            L("Stay on the Boat During the Trip", "Menginap di Kapal Selama Perjalanan"),
            L("Premium Documentation with Drone, GoPro and Mirrorless (Raw Footage Only)",
              "Dokumentasi Premium dengan Drone, GoPro dan Mirrorless (Raw Footage Saja)"),
            L("Meals During the Trip", "Hidangan Selama Perjalanan"),
            L("Mineral Water, Coffee and Tea", "Air Mineral, Kopi dan Teh"),
            L("Guide", "Pemandu"),
            L("Snorkeling Gear", "Peralatan Snorkeling"),
            L("Life Vest", "Life Vest"),
            L("Pick-Up and Drop-Off (Hotel/Airport to Meeting Point, Labuan Bajo Mainland Area)",
              "Transfer Jemput dan Antar (Hotel/Bandara ke Titik Temu, Area Daratan Labuan Bajo)"),
        ],
        "exclusions_private": [
            L("Crew Gratuities", "Gratifikasi Kru"),
            L("Flight Ticket", "Tiket Pesawat"),
            L("Alcoholic and Non-Alcoholic Drinks", "Minuman Beralkohol dan Non-Alkohol"),
            L("Personal Snacks", "Camilan Pribadi"),
            L("Komodo National Park Fee (Subject to Change Based on Prevailing Government Regulations)",
              "Biaya Taman Nasional Komodo (Dapat Berubah Sesuai Peraturan Pemerintah yang Berlaku)"),
            L("Park Drone Permit (Not Mandatory, Request 7 Days Before Trip; Estimated USD 135)",
              "Izin Drone Taman Nasional (Tidak Wajib, Ajukan 7 Hari Sebelum Perjalanan; Estimasi USD 135)"),
        ],
        "exclusions_sharing": [
            L("Crew Gratuities", "Gratifikasi Kru"),
            L("Flight Ticket", "Tiket Pesawat"),
            L("Alcoholic and Non-Alcoholic Drinks", "Minuman Beralkohol dan Non-Alkohol"),
            L("Personal Snacks", "Camilan Pribadi"),
            L("Komodo National Park Fee (Estimated USD 25 Indonesian Citizen / USD 50 Foreigner)",
              "Biaya Taman Nasional Komodo (Estimasi USD 25 WNI / USD 50 WNA)"),
            L("Park Drone Permit (Not Mandatory, Request 7 Days Before Trip; Estimated USD 135)",
              "Izin Drone Taman Nasional (Tidak Wajib, Ajukan 7 Hari Sebelum Perjalanan; Estimasi USD 135)"),
        ],
        "faq": [
            (L("What is Ayvara Cruise?", "Apa itu Ayvara Cruise?"),
             L("Ayvara Cruise is a VIP-class traditional wooden phinisi with seven above-deck, sea-view cabins "
               "for up to 15 guests, sailing Komodo National Park from Labuan Bajo since 1 August 2025.",
               "Ayvara Cruise adalah phinisi kayu tradisional kelas VIP dengan tujuh kabin di atas dek "
               "berpemandangan laut untuk hingga 15 tamu, berlayar di Taman Nasional Komodo dari Labuan Bajo "
               "sejak 1 Agustus 2025.")),
            (L("How many guests and cabins does Ayvara have?", "Berapa jumlah tamu dan kabin di Ayvara?"),
             L("Ayvara has seven sea-view cabins for up to 15 guests: one Master Cabin (sleeps 3), two Deluxe "
               "Cabins and four Superior Cabins (each sleeps 2).",
               "Ayvara memiliki tujuh kabin berpemandangan laut untuk hingga 15 tamu: satu Master Cabin "
               "(hingga 3 orang), dua Deluxe Cabin dan empat Superior Cabin (masing-masing hingga 2 orang).")),
            (L("How much is the Ayvara open trip per person?", "Berapa harga open trip Ayvara per orang?"),
             L("The 3D2N open trip starts from USD 450 per person in a Superior Cabin, USD 530 in a Deluxe "
               "Cabin, and USD 570 in the Master Cabin, at 2027 publish rates.",
               "Open trip 3D2N mulai dari USD 450 per orang di Superior Cabin, USD 530 di Deluxe Cabin, dan "
               "USD 570 di Master Cabin, pada tarif publikasi 2027.")),
            (L("How much does a private charter of Ayvara cost?",
               "Berapa biaya charter pribadi Ayvara?"),
             L("A private charter starts from USD 5,500 for a 2D1N trip with 1-8 guests, rising with both "
               "voyage length (up to 7D6N) and guest count (9-15 guests pays a higher tier).",
               "Charter pribadi mulai dari USD 5,500 untuk perjalanan 2D1N dengan 1-8 tamu, meningkat sesuai "
               "lama perjalanan (hingga 7D6N) dan jumlah tamu (9-15 tamu dikenakan tarif lebih tinggi).")),
            (L("How is Ayvara Cruise booked, and who operates her?",
               "Bagaimana cara memesan Ayvara Cruise, dan siapa operatornya?"),
             L("Ayvara is owned and operated by Komodo Luxury, part of Juara Holding Group, with in-house crew "
               "and maintenance. Availability, cabin allocation and payment are handled by the Komodo Luxury "
               "reservations desk on WhatsApp or by email.",
               "Ayvara dimiliki dan dioperasikan oleh Komodo Luxury, bagian dari Juara Holding Group, dengan "
               "kru dan tim perawatan sendiri. Ketersediaan, alokasi kabin dan pembayaran ditangani oleh "
               "booking desk Komodo Luxury lewat WhatsApp atau email.")),
            (L("What is included in the price?", "Apa saja yang termasuk dalam harga?"),
             L("The price includes staying on the boat, meals, mineral water, coffee and tea, a guide, "
               "snorkeling gear, life vests, and premium raw-footage documentation by drone, GoPro and "
               "mirrorless camera, plus pick-up and drop-off in the Labuan Bajo mainland area.",
               "Harga sudah termasuk menginap di kapal, hidangan, air mineral, kopi dan teh, pemandu, "
               "peralatan snorkeling, life vest, dan dokumentasi premium rekaman mentah dengan drone, GoPro "
               "dan mirrorless, serta pick-up dan drop-off di area daratan Labuan Bajo.")),
            (L("Are Komodo National Park fees included?", "Apakah biaya Taman Nasional Komodo termasuk?"),
             L("No, park fees are set by government regulation and are not included, along with crew "
               "gratuities, flights, drinks and an optional drone permit that needs seven days' notice.",
               "Tidak, biaya taman nasional ditetapkan oleh peraturan pemerintah dan tidak termasuk, bersama "
               "gratifikasi kru, tiket pesawat, minuman, dan izin drone opsional yang memerlukan "
               "pemberitahuan tujuh hari sebelumnya.")),
        ],
        "gallery": ["vessel-golden", "vessel-dusk", "rooftop-deck", "shaded-sundeck", "indoor-dining",
                    "snorkeling"],
    },

    # ---------------------------------------------------------------- Helicopter
    # Reuses the same fact-sheet renderer as the boats above (see boat_detail_sections
    # in build.py, kind="heli"): "cabins" below becomes the scenic-route list, and
    # each route's "badge" replaces the cabin count.
    "sumba-air": {
        "destination": L("Sumba, Indonesia", "Sumba, Indonesia"),
        "depart": L("Departs from the Sumba Air Pad", "Berangkat dari Sumba Air Pad"),
        "about": L(
            "Sumba Air operates private scenic helicopter flights over Sumba, pairing a Bell 407 helicopter "
            "with a set of routes built around the island's beaches, waterfalls, hills and coastline. Every "
            "flight is a private charter for your group, with a pilot and aircraft dedicated to you alone.",
            "Sumba Air mengoperasikan penerbangan helikopter wisata pribadi di atas Sumba, menggunakan "
            "helikopter Bell 407 dengan serangkaian rute yang dirancang mengelilingi pantai, air terjun, "
            "perbukitan, dan garis pantai pulau ini. Setiap penerbangan adalah charter pribadi untuk "
            "rombongan Anda, dengan pilot dan pesawat yang khusus untuk Anda."),
        "facilities_short": L(
            "A pilot briefing before take-off, a route chosen to match the time you have, and a private "
            "cabin for up to 6 guests. Six routes are available, from a 15-minute introduction to Sumba's "
            "landscapes to a 70-minute flight out to remote Salura Island.",
            "Briefing pilot sebelum lepas landas, rute yang dipilih sesuai waktu yang Anda miliki, dan kabin "
            "pribadi untuk hingga 6 tamu. Tersedia enam rute, mulai dari pengenalan 15 menit terhadap "
            "lanskap Sumba hingga penerbangan 70 menit menuju Pulau Salura yang terpencil."),
        "cabins": [
            {"photos": ["route-glimpse"], "name": L("A Glimpse of Sumba", "Sekilas Sumba"), "badge": L("15 mins", "15 menit"),
             "features": [L("Beaches, cliffs and rolling highlands", "Pantai, tebing, dan perbukitan"),
                          L("Sculpted rice terraces", "Sawah berundak"),
                          L("A short, scenic first flight", "Penerbangan singkat pertama yang indah")]},
            {"photos": ["route-sunset"], "name": L("Sunset Over Sumba", "Sunset di Atas Sumba"), "badge": L("20 mins", "20 menit"),
             "features": [L("Coastline, hills and ocean in golden light", "Garis pantai, bukit, dan laut di cahaya keemasan"),
                          L("Timed for sunset", "Diatur waktunya saat matahari terbenam"),
                          L("An atmospheric way to end the day", "Cara berkesan mengakhiri hari")]},
            {"photos": ["route-valleys"], "name": L("Valleys & Waterfalls", "Lembah & Air Terjun"), "badge": L("30 mins", "30 menit"),
             "features": [L("Wanukaka's green valleys", "Lembah hijau Wanukaka"),
                          L("Lapopu Waterfall from above", "Air Terjun Lapopu dari udara"),
                          L("Forested hills and winding rivers", "Bukit berhutan dan sungai berkelok")]},
            {"photos": ["route-southwest"], "name": L("The Untamed Southwest", "Barat Daya yang Liar"), "badge": L("35 mins", "35 menit"),
             "features": [L("Secluded beaches and rugged headlands", "Pantai tersembunyi dan tanjung berbatu"),
                          L("Traditional villages below", "Desa tradisional di bawah"),
                          L("Sweeping southwestern coastline", "Garis pantai barat daya yang luas")]},
            {"photos": ["route-hills"], "name": L("The Painted Hills", "Bukit Berwarna"), "badge": L("50 mins", "50 menit"),
             "features": [L("Tanarara and Hiliwuku hills", "Bukit Tanarara dan Hiliwuku"),
                          L("Colour-shifting landscape", "Lanskap yang berubah warna"),
                          L("A longer, scenic inland route", "Rute darat yang lebih panjang dan indah")]},
            {"photos": ["route-southern"], "name": L("Southern Shores", "Pesisir Selatan"), "badge": L("1 hr 10 mins", "1 jam 10 menit"),
             "features": [L("Remote Salura Island", "Pulau Salura yang terpencil"),
                          L("Deep blue water and untouched coastline", "Air biru pekat dan garis pantai alami"),
                          L("The longest route on offer", "Rute terpanjang yang tersedia")]},
        ],
        "specs": [
            (L("Aircraft", "Pesawat"), "Bell 407 Helicopter"),
            (L("Capacity", "Kapasitas"), L("Up to 6 guests", "Hingga 6 tamu")),
            (L("Base", "Basis"), L("Sumba Air Pad, Sumba", "Sumba Air Pad, Sumba")),
            (L("Charter Type", "Tipe Charter"), L("Private Charter", "Private Charter")),
        ],
        "price_unit": "request",
        "seasons": [
            (L("Scenic Flight Charter", "Charter Penerbangan Wisata"), "", L("On request", "Sesuai permintaan"), None),
        ],
        "faq": [
            (L("How many guests can fly at once?", "Berapa jumlah tamu yang bisa terbang sekaligus?"),
             L("Up to 6 guests per flight aboard the Bell 407.", "Hingga 6 tamu per penerbangan dengan Bell 407.")),
            (L("Can I choose any route and time?", "Bisakah saya memilih rute dan waktu bebas?"),
             L("Yes, every flight is a private charter — we help you choose a route and time that fits your schedule.",
               "Ya, setiap penerbangan adalah charter pribadi — kami membantu Anda memilih rute dan waktu sesuai jadwal Anda.")),
            (L("How much does a flight cost?", "Berapa biaya penerbangannya?"),
             L("Pricing depends on the route and schedule — message us on WhatsApp or the enquiry form and we'll confirm a quote.",
               "Harga tergantung rute dan jadwal — hubungi kami lewat WhatsApp atau formulir enquiry dan kami akan konfirmasi harganya.")),
            (L("How do I make a reservation?", "Bagaimana cara melakukan reservasi?"),
             L("Reserve via WhatsApp or our enquiry form — our team will get back to you shortly.",
               "Reservasi lewat WhatsApp atau formulir enquiry kami — tim kami akan segera merespons.")),
        ],
        "gallery": ["exterior-front", "exterior-side", "cabin-overview", "cabin-seats", "cabin-doorway"],
    },
}
