# -*- coding: utf-8 -*-
"""Site-wide content: contacts, interface text, services, packages and pages.

Edit text here, then run `python _build/build.py` to regenerate the site.
"""

from content_dest import L

CONTACT = {
    "email_enquiry": "hello@komodoandko.com",
    "email_partner": "partnership@komodoandko.com",
    "whatsapp_display": "0823-3929-7918",
    "whatsapp_intl": "6282339297918",  # used for wa.me links
    "company": "PT. Mountclaire Group International",
    "address": "Jl. Frans Nala, Batu Cermin, Labuan Bajo, Kec. Komodo, Kabupaten Manggarai Barat, Nusa Tenggara Tim.",
    # Google Apps Script "Web app" URL that saves enquiries to the Google Sheet and emails
    # the team. Leave empty until it is set up (see tools/google-apps-script/SETUP.md).
    "enquiry_endpoint": "https://script.google.com/macros/s/AKfycbwAu16ED6XwP_X-eK7sjr0NGnXa_NaIHLO1YoNd0I9fbTSJi1jLTbuAZWJqrkD0bza85A/exec",
    "social": [
        ("Instagram", "https://www.instagram.com/komodoandko"),
        ("TikTok", "https://www.tiktok.com/@komodoandko"),
        ("Facebook", "https://www.facebook.com/komodoandko"),
        ("YouTube", "https://www.youtube.com/@komodoandko"),
    ],
}

UI = {
    "nav_services": L("Concierge Service", "Layanan Concierge"),
    "nav_packages": L("Package", "Paket"),
    "nav_destinations": L("Destination", "Destinasi"),
    "nav_enquiry": L("Enquiry", "Hubungi Kami"),
    "all_services": L("All concierge services", "Semua layanan concierge"),
    "all_packages": L("All packages", "Semua paket"),
    "view_all_packages": L("View all packages", "Lihat semua paket"),
    "all_destinations": L("All destinations", "Semua destinasi"),
    "plan_now": L("Plan Now", "Rencanakan Sekarang"),
    "send_enquiry": L("Send an enquiry", "Kirim permintaan"),
    "menu": L("Menu", "Menu"),
    "close": L("Close", "Tutup"),
    "home": L("Home", "Beranda"),
    "view": L("View", "Lihat"),
    "learn_more": L("Learn more", "Selengkapnya"),
    "view_all": L("View all", "Lihat semua"),
    "legal_note": L(
        "",
        "Dokumen ini disediakan dalam bahasa Inggris, yang merupakan versi resmi dan berlaku. Hubungi tim kami jika Anda memerlukan penjelasan dalam bahasa Indonesia.",
    ),
    "on_this_page": L("On this page", "Di halaman ini"),
    "more_destinations": L("More destinations", "Destinasi lainnya"),
    "other_packages": L("Other packages", "Paket lainnya"),
    "price": L("Price", "Harga"),
    "price_on_request": L("On request", "Sesuai permintaan"),
    "duration": L("Duration", "Durasi"),
    "boat": L("Boat", "Kapal"),
    "trip_type": L("Trip type", "Jenis trip"),
    "sample_route": L("Sample itinerary", "Contoh itinerary"),
    "sample_note": L(
        "This is a sample route. We adjust the final plan to the weather, tides, season and what you would like to see.",
        "Ini adalah contoh rute. Rencana akhir kami sesuaikan dengan cuaca, pasang surut, musim, dan keinginan Anda.",
    ),
    "typically_includes": L("Typically includes", "Biasanya sudah termasuk"),
    "includes_note": L(
        "The exact inclusions are confirmed in your personal quote.",
        "Rincian fasilitas yang termasuk akan dikonfirmasi dalam penawaran pribadi Anda.",
    ),
    "day": L("Day", "Hari"),
    "cta_title": L("Ready to plan your Komodo journey?", "Siap merencanakan perjalanan Anda ke Komodo?"),
    "cta_text": L(
        "Tell us your dates, your group and what you would love to do. We will reply with a plan made for you.",
        "Ceritakan tanggal perjalanan, jumlah rombongan, dan apa yang ingin Anda lakukan. Kami akan membalas dengan rencana yang dibuat khusus untuk Anda.",
    ),
    "footer_tagline": L(
        "Concierge service for Komodo National Park and Labuan Bajo.",
        "Layanan concierge untuk Taman Nasional Komodo dan Labuan Bajo.",
    ),
    "footer_enquiry": L("Enquiries", "Pertanyaan & pemesanan"),
    "footer_company": L("Company", "Perusahaan"),
    "footer_office": L("Office", "Kantor"),
    "footer_partner": L("Partnerships", "Kerja sama"),
    "footer_follow": L("Follow us", "Ikuti kami"),
    "footer_explore": L("Explore", "Jelajahi"),
    "privacy": L("Privacy Policy", "Kebijakan Privasi"),
    "about": L("About Us", "Tentang Kami"),
    "rights": L("All rights reserved.", "Hak cipta dilindungi."),
    "lang_label": L("Language", "Bahasa"),
    "discover": L("Discover", "Jelajahi"),
    "view_package": L("View package", "Lihat paket"),
    "prev": L("Previous", "Sebelumnya"),
    "next": L("Next", "Berikutnya"),
    "chat_wa": L("Chat on WhatsApp", "Chat via WhatsApp"),
    "dd_packages": L(
        "Private charters, sharing trips and celebrations at sea.",
        "Sewa kapal pribadi, sharing trip, dan perayaan di laut.",
    ),
    "dd_destinations": L(
        "Two regions we know well: Komodo National Park and the islands of Raja Ampat.",
        "Dua kawasan yang kami kenal dengan baik: Taman Nasional Komodo dan kepulauan Raja Ampat.",
    ),
    "choose_duration": L("Choose a duration", "Pilih durasi"),
    "places_count": L("{n} places", "{n} tempat"),
    "view_region": L("View destinations", "Lihat destinasi"),
    "fleet_length": L("M", "M"),
    "fleet_cabins": L("CABINS", "KABIN"),
    "fleet_guests": L("GUESTS", "TAMU"),
    "fleet_crew": L("CREW", "KRU"),
    "fleet_enquire": L("Enquire about this helicopter", "Tanya tentang helikopter ini"),
    "fleet_learn": L("Learn More", "Pelajari Lebih Lanjut"),
    "fleet_book": L("Book Trip", "Pesan Perjalanan"),
    "fleet_up_to": L("Up to {n} guests", "Hingga {n} tamu"),
    "per_night": L("/ night", "/ malam"),
    "per_package": L("/ package", "/ paket"),
    "min_nights": L("min. {n} nights", "min. {n} malam"),
    "shared_cabin_title": L("Shared Cabin Rates", "Tarif Kabin Berbagi"),
    "per_person_night": L("/ person / night", "/ orang / malam"),
    "cabins_title": L("Cabins", "Kabin"),
    "facilities_title": L("Facilities & Toys", "Fasilitas & Wahana"),
    "gallery_title": L("Gallery", "Galeri"),
    "view_more_photos": L("View More Photos", "Lihat Foto Lainnya"),
    "view_more_faq": L("View More Questions", "Lihat Pertanyaan Lainnya"),
    "view_more_facilities": L("View Full List", "Lihat Daftar Lengkap"),
    "plus_vat": L("plus {pct}% VAT", "plus PPN {pct}%"),
    "about_title": L("About", "Tentang"),
    "facilities_title_short": L("Facilities", "Fasilitas"),
    "boat_class_label": L("Boat Class", "Kelas Kapal"),
    "status_label": L("Status", "Status"),
    "status_available": L("Available", "Tersedia"),
    "destination_label": L("Destination", "Destinasi"),
    "reserve_now": L("Reserve {name} Now", "Reservasi {name} Sekarang"),
    "charter_price_title": L("Charter Price", "Harga Charter"),
    "flight_price_title": L("Flight Price", "Harga Penerbangan"),
    "start_from": L("Start from", "Mulai dari"),
    "technical_spec_title": L("Technical Specification", "Spesifikasi Teknis"),
    "routes_title": L("Routes", "Rute"),
    "heli_class_label": L("Flight Type", "Tipe Penerbangan"),
    "heli_facilities_title": L("The Flight Experience", "Pengalaman Penerbangan"),
    "faq_title": L("FAQ", "FAQ"),
    "faq_heading": L("Frequently Asked Questions", "Pertanyaan yang Sering Diajukan"),
    "details_title": L("Details", "Detail"),
    "inclusions_title": L("Inclusions", "Termasuk"),
    "exclusions_title": L("Exclusions", "Tidak Termasuk"),
    "contract_private_tab": L("Private Charter", "Charter Pribadi"),
    "contract_sharing_tab": L("Sharing Voyage", "Sharing Voyage"),
    "equipment_title": L("Onboard Equipment & Amenities", "Peralatan & Fasilitas di Kapal"),
    "cancellation_title": L("Cancellation Conditions", "Ketentuan Pembatalan"),
    "coming_soon_title": L("Coming Soon", "Segera Hadir"),
    "coming_soon_text": L(
        "We are curating this new tier of phinisi yachts. Details and vessels will be announced soon — "
        "reach out and we will let you know as soon as it opens for charter.",
        "Kami sedang menyiapkan kelas phinisi baru ini. Detail dan kapalnya akan segera diumumkan — "
        "hubungi kami dan kami akan mengabari begitu kelas ini sudah bisa dicharter.",
    ),
}

# ---------------------------------------------------------------------------
# Concierge services
# ---------------------------------------------------------------------------
SERVICES = [
    {
        "slug": "yacht-boat-phinisi",
        "name": L("Yacht", "Yacht"),
        "short": L(
            "From crewed luxury phinisi to comfortable deluxe boats, the right yacht for your group.",
            "Dari phinisi mewah lengkap dengan kru hingga kapal deluxe yang nyaman, yacht yang tepat untuk rombongan Anda.",
        ),
        "pic": ("padar-island", "70% 70%", "200%"),
        "intro": L(
            "The boat shapes your whole trip. We match you with a vessel that fits your group, your style and your budget, "
            "and we handle the booking, the crew briefing and the route.",
            "Kapal menentukan pengalaman perjalanan Anda. Kami mencarikan kapal yang sesuai dengan rombongan, gaya perjalanan, dan anggaran Anda, "
            "lalu mengurus pemesanan, koordinasi dengan kru, hingga rutenya.",
        ),
        "items": [
            ("ultra", L("Ultra", "Ultra"), L(
                "Our new top tier of phinisi, above VVIP — coming soon.",
                "Kelas phinisi baru kami, di atas VVIP — segera hadir.",
            )),
            ("vvip", L("VVIP", "VVIP"), L(
                "Our most exclusive phinisi yachts: spacious suites, a dedicated crew and chef, and a route planned entirely around you.",
                "Phinisi paling eksklusif kami: kabin suite yang luas, kru dan chef khusus, serta rute yang sepenuhnya disesuaikan untuk Anda.",
            )),
            ("vip", L("VIP", "VIP"), L(
                "Elegant phinisi with private cabins, attentive crew and comfortable decks to relax on between islands.",
                "Phinisi elegan dengan kabin pribadi, kru yang sigap, dan dek yang nyaman untuk bersantai di sela perjalanan antarpulau.",
            )),
            ("deluxe", L("Deluxe", "Deluxe"), L(
                "Comfortable, good-value boats with private cabins, a relaxed way to explore the park over one or more nights.",
                "Kapal yang nyaman dan bernilai baik dengan kabin pribadi, cara santai untuk menjelajahi taman nasional selama satu malam atau lebih.",
            )),
        ],
    },
    {
        "slug": "experiences",
        "name": L("Experiences", "Pengalaman"),
        "short": L(
            "Island hopping, snorkeling, diving and celebrations, arranged around you.",
            "Island hopping, snorkeling, diving, hingga perayaan istimewa, diatur sesuai keinginan Anda.",
        ),
        "pic": ("padar-island", "40% 85%", "230%"),
        "intro": L(
            "Every guest comes to Komodo for something different. Tell us what matters to you and we will build the days around it, "
            "with trusted guides, dive centres and crews.",
            "Setiap tamu datang ke Komodo dengan tujuan yang berbeda. Ceritakan apa yang penting bagi Anda, dan kami akan menyusun hari-hari Anda di sekitarnya, "
            "bersama pemandu, pusat selam, dan kru terpercaya.",
        ),
        "items": [
            ("island-hopping", L("Island Hopping", "Island Hopping"), L(
                "Padar, Komodo, Pink Beach and quieter islands in between, in an order that avoids the crowds.",
                "Padar, Komodo, Pink Beach, dan pulau-pulau yang lebih sepi di antaranya, dengan urutan yang menghindari keramaian.",
            )),
            ("snorkeling", L("Snorkeling", "Snorkeling"), L(
                "Manta rays, turtles and coral gardens, with a guide who knows the tides and the best spots.",
                "Pari manta, penyu, dan taman karang, bersama pemandu yang memahami pasang surut dan lokasi terbaik.",
            )),
            ("diving", L("Diving", "Diving"), L(
                "Fun dives and courses with established dive centres, from gentle reefs to world-class current dives.",
                "Fun dive dan kursus selam bersama pusat selam terpercaya, dari terumbu yang tenang hingga titik selam berarus kelas dunia.",
            )),
            ("water-activities", L("Water Activities", "Aktivitas Air"), L(
                "Kayaking, paddleboarding and swimming stops, added wherever the water is calm.",
                "Kayak, paddleboard, dan berenang, ditambahkan di setiap lokasi dengan air yang tenang.",
            )),
            ("honeymoon", L("Honeymoon", "Honeymoon"), L(
                "Private yachts, sunset dinners on deck and quiet beaches for two.",
                "Yacht pribadi, makan malam saat matahari terbenam di dek, dan pantai yang tenang hanya untuk berdua.",
            )),
            ("anniversary", L("Anniversary", "Anniversary"), L(
                "A celebration at sea, with decorations, a special dinner and moments planned in advance.",
                "Perayaan di atas laut, lengkap dengan dekorasi, makan malam istimewa, dan momen yang sudah direncanakan.",
            )),
            ("corporate-event", L("Corporate Event", "Corporate Event"), L(
                "Team trips, incentive travel and events, with boats, transport and schedules coordinated for the whole group.",
                "Trip tim, perjalanan insentif, dan acara perusahaan, dengan kapal, transportasi, dan jadwal yang dikoordinasikan untuk seluruh rombongan.",
            )),
            ("helicopter-tour", L("Helicopter Transfer/Tour", "Transfer/Tur Helikopter"), L(
                "A scenic flight over Komodo National Park, or a fast helicopter transfer in and out of Labuan Bajo.",
                "Penerbangan panorama di atas Taman Nasional Komodo, atau transfer helikopter yang cepat masuk dan keluar Labuan Bajo.",
            )),
        ],
    },
    {
        "slug": "stays",
        "name": L("Stays", "Akomodasi"),
        "short": L(
            "Hotels, resorts and villas in Labuan Bajo, chosen to match your trip.",
            "Hotel, resor, dan villa di Labuan Bajo, dipilih sesuai perjalanan Anda.",
        ),
        "pic": ("padar-island", "55% 30%", "240%"),
        "intro": L(
            "Where you stay before and after your time at sea matters. We recommend and book places we know well, "
            "and time your check-in and check-out around your boat.",
            "Tempat menginap sebelum dan sesudah perjalanan laut sangatlah penting. Kami merekomendasikan dan memesan tempat yang kami kenal dengan baik, "
            "serta menyesuaikan waktu check-in dan check-out dengan jadwal kapal Anda.",
        ),
        "items": [
            ("hotel", L("Hotel", "Hotel"), L(
                "Boutique and city hotels in Labuan Bajo, with transfers to the harbour arranged.",
                "Hotel butik dan hotel kota di Labuan Bajo, termasuk pengaturan transfer ke pelabuhan.",
            )),
            ("resort", L("Resort", "Resor"), L(
                "Full-service resorts with sea views, pools and dining, for a more relaxed stay before or after your trip.",
                "Resor dengan layanan lengkap, pemandangan laut, kolam renang, dan restoran, untuk menginap lebih santai sebelum atau sesudah perjalanan.",
            )),
            ("villa", L("Villa", "Villa"), L(
                "Private villas for families, groups and couples who want space and privacy.",
                "Villa pribadi untuk keluarga, rombongan, dan pasangan yang menginginkan ruang dan privasi.",
            )),
        ],
    },
    {
        "slug": "ground-transportation",
        "name": L("Transportation", "Transportasi"),
        "short": L(
            "Helicopter transfers and car rental to move around Labuan Bajo with ease.",
            "Transfer helikopter dan sewa mobil untuk bergerak dengan mudah di Labuan Bajo.",
        ),
        "pic": ("padar-island", "30% 45%", "250%"),
        "intro": L(
            "Arrive, transfer and move between the airport, your hotel and the harbour without thinking about it. "
            "Every ride is timed to your flights and your boat.",
            "Tiba, berpindah, dan bepergian antara bandara, hotel, dan pelabuhan tanpa perlu memikirkannya. "
            "Setiap perjalanan disesuaikan dengan jadwal penerbangan dan kapal Anda.",
        ),
        "items": [
            ("helicopter", L("Helicopter", "Helikopter"), L(
                "Fast helicopter transfers between the airport, your hotel or remote areas, saving hours over road or boat.",
                "Transfer helikopter yang cepat antara bandara, hotel, atau area terpencil, menghemat waktu dibanding jalur darat atau laut.",
            )),
            ("car-rent", L("Car Rent", "Sewa Mobil"), L(
                "Self-drive or chauffeured car rental in Labuan Bajo, for guests who want to explore at their own pace.",
                "Sewa mobil lepas kunci atau dengan sopir di Labuan Bajo, untuk tamu yang ingin menjelajah dengan ritme sendiri.",
            )),
        ],
    },
]

# ---------------------------------------------------------------------------
# Fleet: named vessels shown on the yacht category pages and the helicopter
# experience page. Keyed by the same "service/item" slug used in OFFERS.
# Each boat is (slug, name, length_m, cabins, guests).
# ---------------------------------------------------------------------------
FLEET = {
    "yacht-boat-phinisi/vvip": [
        ("mutiara-laut", "Mutiara Laut", "46", 7, 15),
        ("si-datu-bua", "Si Datu Bua", "40", 3, 6),
        ("celestia", "Celestia", "45", 7, 14),
        ("aliikai-voyage", "Aliikai Voyage", "40", 7, 15),
        ("silolona", "Silolona", "50", 5, 10),
        ("kayra-phinisi", "Kayra Phinisi", "37", 4, 8),
        ("anne-bonny", "Anne Bonny", "30", 3, 9),
        ("kailana-premier", "Kailana Premier", "40", 8, 19),
        ("samsara-samudra", "Samsara Samudra", "42", 6, 12),
        ("the-oracle", "The Oracle", "35", 3, 6),
    ],
    "yacht-boat-phinisi/vip": [
        ("catnazse", "Catnazse", "34.4", 8, 18),
        ("naturalia", "Naturalia", "33.45", 8, 24),
        ("jakare", "Jakare", "30", 5, 10),
        ("seahorse", "Seahorse", "33", 8, 16),
        ("ambai", "Ambai", "32", 8, 16),
        ("ikan-kayu", "Ikan Kayu", "32", 5, 13),
        ("malca", "Malca", "30", 7, 21),
        ("ayvara", "Ayvara", "25", 7, 15),
    ],
    "yacht-boat-phinisi/deluxe": [
        ("jinggo-janggo", "Jinggo Janggo", "22", 2, 5),
    ],
}

# Helicopter fleet: (slug, name, aircraft, guests) shown on the helicopter-tour
# and ground-transportation helicopter pages.
HELICOPTER_FLEET = {
    "experiences/helicopter-tour": [
        ("sumba-air", "Sumba Air", "Bell 407 Helicopter", 6),
    ],
    "ground-transportation/helicopter": [
        ("sumba-air", "Sumba Air", "Bell 407 Helicopter", 6),
    ],
}

# ---------------------------------------------------------------------------
# Packages
# ---------------------------------------------------------------------------
INCLUDES_BOAT = [
    L("Boat with captain and crew", "Kapal beserta kapten dan kru"),
    L("Meals on board, drinking water, coffee and tea", "Makan di kapal, air minum, kopi, dan teh"),
    L("Snorkeling equipment", "Peralatan snorkeling"),
    L("Pick-up and drop-off in Labuan Bajo", "Antar-jemput di Labuan Bajo"),
    L("Trip coordination before and during your journey", "Koordinasi perjalanan sebelum dan selama trip"),
]

RAJA_AMPAT_INCLUDES = [
    L("Boat with captain and crew", "Kapal beserta kapten dan kru"),
    L("Meals on board, drinking water, coffee and tea", "Makan di kapal, air minum, kopi, dan teh"),
    L("Snorkeling equipment", "Peralatan snorkeling"),
    L("Pick-up and drop-off at Waisai or Sorong", "Antar-jemput di Waisai atau Sorong"),
    L("Trip coordination before and during your journey", "Koordinasi perjalanan sebelum dan selama trip"),
]

# ---------------------------------------------------------------------------
# Komodo Tour durations are built from a shared set of day blocks: a core of
# three exploration days, a closing "back to Labuan Bajo" day, and a pool of
# extra days added as the duration grows, so every length (2D1N up to
# 11D10N) reads as one continuous, unrepeated itinerary.
# ---------------------------------------------------------------------------
KOMODO_CORE_DAYS = [
    L("Labuan Bajo pick-up, Kelor Island and Manjarite, sunset at Kalong Island.",
      "Penjemputan di Labuan Bajo, Pulau Kelor dan Manjarite, matahari terbenam di Pulau Kalong."),
    L("Rinca Island trek, Padar Island sunset hike and a quiet anchorage overnight.",
      "Trekking di Pulau Rinca, pendakian sore di Pulau Padar, dan bermalam di tempat berlabuh yang tenang."),
    L("Pink Beach, Komodo Island, Batu Bolong, Taka Makassar and Manta Point.",
      "Pink Beach, Pulau Komodo, Batu Bolong, Taka Makassar, dan Manta Point."),
]
KOMODO_FINAL_DAY = L("Siaba Island turtles, Sebayur or Kanawa Island, then back to Labuan Bajo.",
                     "Penyu di Pulau Siaba, Pulau Sebayur atau Kanawa, lalu kembali ke Labuan Bajo.")
KOMODO_EXTRA_DAYS = [
    L("A full day for diving or relaxed snorkeling around Batu Bolong and nearby reefs, with an experienced guide for every level.",
      "Satu hari penuh untuk menyelam atau snorkeling santai di sekitar Batu Bolong dan terumbu di sekitarnya, bersama pemandu berpengalaman untuk setiap level."),
    L("A slow day at a quiet anchorage: kayaking, paddleboarding and long swims, with lunch on deck and nowhere you need to be.",
      "Hari yang santai di tempat berlabuh yang tenang: berkayak, paddleboard, dan berenang sepuasnya, dengan makan siang di dek dan tanpa jadwal yang mengikat."),
    L("A visit to Kampung Komodo, the fishing village on Komodo Island, followed by another stop at Taka Makassar as the tide changes the sandbank's shape.",
      "Mengunjungi Kampung Komodo, desa nelayan di Pulau Komodo, lalu singgah kembali di Taka Makassar saat pasang surut mengubah bentuk gosong pasirnya."),
    L("A second sunrise hike on Padar from a quieter trail, followed by an unhurried afternoon at Sebayur Island.",
      "Pendakian matahari terbit kedua di Padar melalui jalur yang lebih sepi, dilanjutkan dengan sore yang santai di Pulau Sebayur."),
    L("A return visit to Manta Point for another chance to swim with manta rays, with time after to relax on a quiet beach.",
      "Kembali ke Manta Point untuk kesempatan lain berenang bersama pari manta, dengan waktu santai di pantai yang tenang setelahnya."),
    L("A free day at your own pace: swim, read on deck or ask the crew to revisit any island you loved, weather and tides allowing.",
      "Hari bebas sesuai keinginan Anda: berenang, bersantai di dek, atau minta kru untuk kembali ke pulau favorit Anda, sesuai cuaca dan pasang surut."),
    L("A relaxed cruise back toward Labuan Bajo, with stops to swim wherever the water looks best along the way.",
      "Pelayaran santai kembali ke Labuan Bajo, dengan beberapa kali berhenti untuk berenang di tempat-tempat dengan air terbaik yang dilewati."),
]


def komodo_days(n_extra):
    return KOMODO_CORE_DAYS + KOMODO_EXTRA_DAYS[:n_extra] + [KOMODO_FINAL_DAY]


def komodo_intro(days, nights, note=""):
    base_en = f"{days} days and {nights} nights at sea on a private charter, with a route built entirely around you."
    base_id = f"{days} hari {nights} malam di laut dengan charter pribadi, dengan rute yang sepenuhnya dirancang untuk Anda."
    if note:
        base_en += " " + note[0]
        base_id += " " + note[1]
    return L(base_en, base_id)


KOMODO_TOUR_VARIANTS = [
    {
        "slug": "1-day-private",
        "name": L("1 Day Trip (Private)", "1 Day Trip (Private)"),
        "pic": ("padar-island", "50% 40%", "180%"),
        "duration": L("1 day", "1 hari"),
        "boat": L("Private speedboat", "Speedboat private"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": L(
            "A private speedboat for your group alone, with timing and stops adjusted to you, to see the highlights of "
            "Komodo National Park in a single day.",
            "Speedboat pribadi hanya untuk rombongan Anda, dengan waktu dan tujuan yang disesuaikan, untuk menikmati destinasi "
            "utama Taman Nasional Komodo dalam satu hari.",
        ),
        "days": [
            L("Early departure from Labuan Bajo, Padar Island hike, Pink Beach, Komodo Island trek, Taka Makassar, Manta Point and Kanawa Island, back by late afternoon.",
              "Berangkat pagi dari Labuan Bajo, mendaki Pulau Padar, Pink Beach, trekking di Pulau Komodo, Taka Makassar, Manta Point, dan Pulau Kanawa, kembali menjelang sore."),
        ],
        "includes": [
            L("Speedboat with captain and crew", "Speedboat beserta kapten dan kru"),
            L("Lunch, drinking water and snacks", "Makan siang, air minum, dan camilan"),
            L("Snorkeling equipment", "Peralatan snorkeling"),
            L("Hotel pick-up and drop-off in Labuan Bajo", "Antar-jemput hotel di Labuan Bajo"),
        ],
    },
    {
        "slug": "1-day-sharing",
        "name": L("1 Day Trip (Sharing)", "1 Day Trip (Sharing)"),
        "pic": ("padar-island", "50% 40%", "180%"),
        "duration": L("1 day", "1 hari"),
        "boat": L("Sharing speedboat", "Speedboat sharing"),
        "type": L("Sharing", "Sharing"),
        "price": None,
        "intro": L(
            "Join a small group on a fixed route by speedboat, a great-value way to see the highlights of Komodo National "
            "Park in a single day.",
            "Bergabung dengan rombongan kecil di speedboat dengan rute yang sudah ditentukan, cara hemat untuk melihat "
            "destinasi utama Taman Nasional Komodo dalam sehari.",
        ),
        "days": [
            L("Early departure from Labuan Bajo, Padar Island hike, Pink Beach, Komodo Island trek, Taka Makassar, Manta Point and Kanawa Island, back by late afternoon.",
              "Berangkat pagi dari Labuan Bajo, mendaki Pulau Padar, Pink Beach, trekking di Pulau Komodo, Taka Makassar, Manta Point, dan Pulau Kanawa, kembali menjelang sore."),
        ],
        "includes": [
            L("Speedboat with captain and crew", "Speedboat beserta kapten dan kru"),
            L("Lunch, drinking water and snacks", "Makan siang, air minum, dan camilan"),
            L("Snorkeling equipment", "Peralatan snorkeling"),
            L("Hotel pick-up and drop-off in Labuan Bajo", "Antar-jemput hotel di Labuan Bajo"),
        ],
    },
    {
        "slug": "2d1n-private",
        "name": L("2D1N (Private)", "2D1N (Private)"),
        "pic": ("padar-island", "62% 62%", "190%"),
        "duration": L("2 days, 1 night", "2 hari 1 malam"),
        "boat": L("Private yacht charter", "Sewa yacht pribadi"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": L(
            "A private yacht charter for 2 days and 1 night, just for you and your group. Sail at your own pace, wake up "
            "near Padar for sunrise and see the highlights of the park without sharing the deck.",
            "Sewa yacht pribadi selama 2 hari 1 malam, hanya untuk Anda dan rombongan. Berlayar sesuai ritme Anda, bangun "
            "di dekat Padar untuk menyaksikan matahari terbit, dan nikmati destinasi terbaik taman nasional tanpa berbagi kapal.",
        ),
        "days": [
            L("Labuan Bajo pick-up, Kelor Island hike and snorkel, Rinca Island dragon trek, sunset at Kalong Island and overnight on board.",
              "Penjemputan di Labuan Bajo, mendaki dan snorkeling di Pulau Kelor, trekking komodo di Pulau Rinca, matahari terbenam di Pulau Kalong, dan menginap di kapal."),
            L("Sunrise hike on Padar Island, Pink Beach, Komodo Island trek, Taka Makassar and Manta Point, then back to Labuan Bajo.",
              "Pendakian matahari terbit di Pulau Padar, Pink Beach, trekking di Pulau Komodo, Taka Makassar dan Manta Point, lalu kembali ke Labuan Bajo."),
        ],
        "includes": INCLUDES_BOAT,
    },
    {
        "slug": "3d2n-private",
        "name": L("3D2N (Private)", "3D2N (Private)"),
        "pic": ("padar-island", "85% 40%", "240%"),
        "duration": L("3 days, 2 nights", "3 hari 2 malam"),
        "boat": L("Phinisi or yacht", "Phinisi atau yacht"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": L(
            "Three days and two nights at sea is the ideal length for most guests: enough time to see the famous sights, "
            "swim with turtles and mantas, and still have slow moments on deck.",
            "Tiga hari dua malam di laut adalah durasi yang ideal bagi sebagian besar tamu: cukup waktu untuk melihat "
            "tempat-tempat terkenal, berenang bersama penyu dan pari manta, sekaligus menikmati waktu santai di dek.",
        ),
        "days": [
            L("Labuan Bajo pick-up, Kelor Island, Rinca Island dragon trek and sunset at Kalong Island.",
              "Penjemputan di Labuan Bajo, Pulau Kelor, trekking komodo di Pulau Rinca, dan matahari terbenam di Pulau Kalong."),
            L("Padar Island sunrise, Pink Beach, Komodo Island, Taka Makassar and Manta Point.",
              "Matahari terbit di Pulau Padar, Pink Beach, Pulau Komodo, Taka Makassar, dan Manta Point."),
            L("Siaba Island turtles, Kanawa Island, then back to Labuan Bajo.",
              "Penyu di Pulau Siaba, Pulau Kanawa, lalu kembali ke Labuan Bajo."),
        ],
        "includes": INCLUDES_BOAT,
    },
    {
        "slug": "3d2n-sharing",
        "name": L("3D2N (Sharing)", "3D2N (Sharing)"),
        "pic": ("padar-island", "20% 80%", "220%"),
        "duration": L("3 days, 2 nights", "3 hari 2 malam"),
        "boat": L("Shared yacht", "Yacht bersama"),
        "type": L("Sharing", "Sharing"),
        "price": L("From USD 300 per person", "Mulai USD 300 per orang"),
        "intro": L(
            "Join other travellers on a yacht for 3 days and 2 nights. It is a great-value way to see the best of Komodo, "
            "with your own cabin and the crew taking care of everything.",
            "Bergabung bersama wisatawan lain di atas yacht selama 3 hari 2 malam. Cara hemat untuk menikmati keindahan "
            "terbaik Komodo, dengan kabin sendiri dan kru yang mengurus semuanya.",
        ),
        "days": [
            L("Labuan Bajo pick-up, Kelor Island, snorkeling at Manjarite and sunset at Kalong Island.",
              "Penjemputan di Labuan Bajo, Pulau Kelor, snorkeling di Manjarite, dan matahari terbenam di Pulau Kalong."),
            L("Padar Island sunrise, Pink Beach, Komodo Island trek, Taka Makassar and Manta Point.",
              "Matahari terbit di Pulau Padar, Pink Beach, trekking di Pulau Komodo, Taka Makassar, dan Manta Point."),
            L("Turtles at Siaba Island, Kanawa Island, then back to Labuan Bajo in the afternoon.",
              "Melihat penyu di Pulau Siaba, Pulau Kanawa, lalu kembali ke Labuan Bajo pada sore hari."),
        ],
        "includes": INCLUDES_BOAT,
    },
    {
        "slug": "4d3n-private",
        "name": L("4D3N (Private)", "4D3N (Private)"),
        "pic": ("padar-island", "10% 55%", "260%"),
        "duration": L("4 days, 3 nights", "4 hari 3 malam"),
        "boat": L("Phinisi or yacht", "Phinisi atau yacht"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": L(
            "Four days lets you explore further and at a slower pace, adding quieter islands, more time in the water and "
            "dives at sites like Batu Bolong.",
            "Empat hari memberi Anda waktu untuk menjelajah lebih jauh dengan ritme yang lebih santai, termasuk "
            "pulau-pulau yang lebih sepi, lebih banyak waktu di air, dan menyelam di titik seperti Batu Bolong.",
        ),
        "days": komodo_days(0),
        "includes": INCLUDES_BOAT,
    },
]
for _n, _dn in ((5, 4), (6, 5), (7, 6), (8, 7), (9, 8), (10, 9), (11, 10)):
    KOMODO_TOUR_VARIANTS.append({
        "slug": f"{_n}d{_dn}n-private",
        "name": L(f"{_n}D{_dn}N (Private)", f"{_n}D{_dn}N (Private)"),
        "pic": ("padar-island", f"{(_n * 13) % 100}% {(_n * 29) % 100}%", "230%"),
        "duration": L(f"{_n} days, {_dn} nights", f"{_n} hari {_dn} malam"),
        "boat": L("Phinisi or yacht", "Phinisi atau yacht"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": komodo_intro(_n, _dn, (
            "A longer private charter reaches the quieter corners of the park as well as the famous sights, at a slow, unhurried pace.",
            "Charter pribadi yang lebih lama menjangkau sudut-sudut taman nasional yang lebih sepi selain destinasi terkenal, dengan ritme yang santai dan tidak terburu-buru.",
        )),
        "days": komodo_days(_n - 4),
        "includes": INCLUDES_BOAT,
    })


# ---------------------------------------------------------------------------
# Raja Ampat Tour durations are built the same way: a core route through
# Sauwandarek, Pasir Timbul, Harfat, Piaynemo, Wayag Island and Dafalen,
# closing with the return to Waisai or Sorong, with extra days added for
# longer charters.
# ---------------------------------------------------------------------------
RAJA_CORE_DAYS = [
    L("Pick-up in Waisai or Sorong and transfer to the boat, afternoon snorkel and village visit at Sauwandarek.",
      "Penjemputan di Waisai atau Sorong dan transfer ke kapal, sore hari snorkeling dan mengunjungi desa Sauwandarek."),
    L("Morning at the Pasir Timbul sandbank, afternoon exploring the quiet bay at Harfat.",
      "Pagi hari di gosong pasir Pasir Timbul, sore hari menjelajahi teluk yang tenang di Harfat."),
    L("Sail to Piaynemo, climb the viewpoint staircase and swim in the lagoon below.",
      "Berlayar ke Piaynemo, menaiki tangga titik pandang dan berenang di laguna di bawahnya."),
    L("A full day at Wayag Island: the hike to the viewpoint and swimming among the karst islands.",
      "Satu hari penuh di Pulau Wayag: mendaki ke titik pandang dan berenang di antara pulau-pulau karst."),
    L("A relaxed day around Dafalen, swimming and unwinding on deck.",
      "Hari yang santai di sekitar Dafalen, berenang dan bersantai di dek."),
    L("A snorkeling stop in the Dampier Strait reefs on the way back, with time to relax on deck.",
      "Singgah untuk snorkeling di terumbu Selat Dampier dalam perjalanan kembali, dengan waktu untuk bersantai di dek."),
]
RAJA_FINAL_DAY = L("Return to Waisai or Sorong and disembark.", "Kembali ke Waisai atau Sorong dan turun dari kapal.")
RAJA_EXTRA_DAYS = [
    L("A full day of diving or snorkeling among the reefs of the Dampier Strait, some of the richest in Raja Ampat.",
      "Satu hari penuh untuk menyelam atau snorkeling di terumbu Selat Dampier, salah satu yang terkaya di Raja Ampat."),
    L("A relaxed visit to a nearby village to see daily life and local crafts, followed by a quiet snorkel close to shore.",
      "Mengunjungi desa terdekat dengan santai untuk melihat kehidupan sehari-hari dan kerajinan lokal, dilanjutkan dengan snorkeling tenang di dekat pantai."),
    L("A free day at your own pace: swim, relax on deck, or ask the crew to return to any island that caught your eye.",
      "Hari bebas sesuai keinginan Anda: berenang, bersantai di dek, atau minta kru untuk kembali ke pulau yang menarik perhatian Anda."),
    L("A return visit to Piaynemo or Wayag for another chance at the view in calmer morning light, followed by swimming in the lagoon.",
      "Kembali ke Piaynemo atau Wayag untuk kesempatan lain menikmati pemandangan dengan cahaya pagi yang lebih tenang, dilanjutkan berenang di laguna."),
]


def raja_ampat_days(n_extra):
    return RAJA_CORE_DAYS + RAJA_EXTRA_DAYS[:n_extra] + [RAJA_FINAL_DAY]


RAJA_AMPAT_TOUR_VARIANTS = []
for _n, _dn, _extra in ((7, 6, 0), (9, 8, 2), (11, 10, 4)):
    RAJA_AMPAT_TOUR_VARIANTS.append({
        "slug": f"{_n}d{_dn}n-private",
        "name": L(f"{_n}D{_dn}N (Private)", f"{_n}D{_dn}N (Private)"),
        "pic": ("padar-island", f"{(_n * 17) % 100}% {(_n * 11) % 100}%", "220%"),
        "duration": L(f"{_n} days, {_dn} nights", f"{_n} hari {_dn} malam"),
        "boat": L("Liveaboard phinisi or yacht", "Liveaboard phinisi atau yacht"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": L(
            f"A private liveaboard charter of {_n} days and {_dn} nights through Raja Ampat's karst islands and reefs, "
            "from the viewpoints at Piaynemo and Wayag to the village and sandbank stops in between.",
            f"Charter liveaboard pribadi selama {_n} hari {_dn} malam menjelajahi pulau karst dan terumbu Raja Ampat, "
            "dari titik pandang di Piaynemo dan Wayag hingga persinggahan desa dan gosong pasir di antaranya.",
        ),
        "days": raja_ampat_days(_extra),
        "includes": RAJA_AMPAT_INCLUDES,
    })


PACKAGES = [
    {
        "slug": "komodo-tour",
        "home": True,
        "name": L("Komodo Tour", "Komodo Tour"),
        "pic": ("padar-island", "62% 62%", "190%"),
        "duration": L("1 to 11 days", "1 hingga 11 hari"),
        "boat": L("Speedboat, yacht or phinisi", "Speedboat, yacht, atau phinisi"),
        "type": L("Private or sharing", "Private atau sharing"),
        "price": None,
        "intro": L(
            "Every way to see Komodo National Park, from a single day by speedboat to an eleven-day private charter. "
            "Choose a duration below and we will tailor the route to your dates and group.",
            "Semua cara untuk menjelajahi Taman Nasional Komodo, dari satu hari dengan speedboat hingga charter pribadi "
            "sebelas hari. Pilih durasi di bawah ini dan kami akan menyesuaikan rute dengan tanggal dan rombongan Anda.",
        ),
        "variants": KOMODO_TOUR_VARIANTS,
    },
    {
        "slug": "raja-ampat-tour",
        "home": True,
        "name": L("Raja Ampat Tour", "Raja Ampat Tour"),
        "pic": ("padar-island", "50% 20%", "cover"),
        "duration": L("7 to 11 days", "7 hingga 11 hari"),
        "boat": L("Liveaboard phinisi or yacht", "Liveaboard phinisi atau yacht"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": L(
            "A private liveaboard journey through Raja Ampat, from the karst islands of Wayag and Piaynemo to the "
            "reefs and villages around them. Choose a duration below and we will plan the route around you.",
            "Perjalanan liveaboard pribadi menjelajahi Raja Ampat, dari pulau karst Wayag dan Piaynemo hingga terumbu "
            "dan desa di sekitarnya. Pilih durasi di bawah ini dan kami akan merencanakan rute sesuai keinginan Anda.",
        ),
        "variants": RAJA_AMPAT_TOUR_VARIANTS,
    },
    {
        "slug": "anniversary",
        "name": L("Anniversary Package", "Paket Anniversary"),
        "pic": ("padar-island", "40% 30%", "220%"),
        "duration": L("Flexible", "Fleksibel"),
        "boat": L("Private yacht", "Yacht pribadi"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": L(
            "Celebrate your years together somewhere unforgettable. We plan a private trip with the moments that matter to you, "
            "from a surprise set-up on board to a special dinner under the stars.",
            "Rayakan tahun-tahun kebersamaan Anda di tempat yang tak terlupakan. Kami merencanakan perjalanan pribadi dengan momen-momen yang berarti bagi Anda, "
            "mulai dari kejutan di atas kapal hingga makan malam istimewa di bawah bintang.",
        ),
        "highlights": [
            L("Private yacht and a route chosen for you", "Yacht pribadi dan rute yang dipilih khusus untuk Anda"),
            L("Decorations, cake and a special dinner", "Dekorasi, kue, dan makan malam istimewa"),
            L("Surprise moments planned in advance", "Momen kejutan yang direncanakan sebelumnya"),
            L("Optional photographer to capture the day", "Pilihan fotografer untuk mengabadikan momen"),
        ],
    },
    {
        "slug": "honeymoon",
        "home": True,
        "name": L("Honeymoon Package", "Paket Honeymoon"),
        "pic": ("padar-island", "78% 88%", "240%"),
        "duration": L("Flexible", "Fleksibel"),
        "boat": L("Private yacht", "Yacht pribadi"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": L(
            "A private journey for two: a yacht to yourselves, sunrise on Padar, quiet beaches and dinner on deck as the sun goes down. "
            "We take care of every detail so you can simply enjoy each other.",
            "Perjalanan pribadi untuk berdua: yacht hanya untuk Anda, matahari terbit di Padar, pantai yang tenang, dan makan malam di dek saat matahari terbenam. "
            "Kami mengurus setiap detailnya agar Anda bisa menikmati kebersamaan.",
        ),
        "highlights": [
            L("Private yacht with a cabin prepared for two", "Yacht pribadi dengan kabin yang disiapkan untuk berdua"),
            L("Romantic dinner on deck at sunset", "Makan malam romantis di dek saat matahari terbenam"),
            L("Padar sunrise and quiet beach stops", "Matahari terbit di Padar dan singgah di pantai yang sepi"),
            L("Optional photographer and hotel or villa stay", "Pilihan fotografer serta menginap di hotel atau villa"),
        ],
    },
    {
        "slug": "corporate-event",
        "home": True,
        "name": L("Corporate Event", "Corporate Event"),
        "pic": ("padar-island", "50% 75%", "170%"),
        "duration": L("Flexible", "Fleksibel"),
        "boat": L("One or more boats", "Satu atau beberapa kapal"),
        "type": L("Group", "Rombongan"),
        "price": None,
        "intro": L(
            "Team trips, incentive travel and company events in Komodo, planned end to end. "
            "We coordinate boats, hotels, transport and schedules for the whole group, and stay on hand throughout.",
            "Trip tim, perjalanan insentif, dan acara perusahaan di Komodo, direncanakan dari awal hingga akhir. "
            "Kami mengoordinasikan kapal, hotel, transportasi, dan jadwal untuk seluruh rombongan, serta selalu siap membantu selama acara.",
        ),
        "highlights": [
            L("Boats and hotels for groups of any size", "Kapal dan hotel untuk rombongan berbagai ukuran"),
            L("Group transport and airport transfers", "Transportasi rombongan dan transfer bandara"),
            L("Team activities, dinners and event set-ups", "Aktivitas tim, makan malam, dan persiapan acara"),
            L("One point of contact for the whole trip", "Satu kontak untuk seluruh perjalanan"),
        ],
    },
    {
        "slug": "yacht-party",
        "name": L("Yacht Party", "Yacht Party"),
        "pic": ("padar-island", "55% 95%", "250%"),
        "duration": L("Flexible", "Fleksibel"),
        "boat": L("Private yacht", "Yacht pribadi"),
        "type": L("Group", "Rombongan"),
        "price": None,
        "intro": L(
            "A private yacht turned into a party at sea: music, drinks and decorations set up around a sunset cruise through "
            "the park. A memorable way to celebrate a birthday, a reunion or simply being together.",
            "Yacht pribadi yang disulap menjadi pesta di laut: musik, minuman, dan dekorasi yang disiapkan di sepanjang "
            "pelayaran matahari terbenam di taman nasional. Cara yang berkesan untuk merayakan ulang tahun, reuni, atau sekadar berkumpul.",
        ),
        "highlights": [
            L("Private yacht charter with sound system and lighting", "Charter yacht pribadi dengan sistem suara dan lampu"),
            L("Decorations, drinks and catering arranged for your group", "Dekorasi, minuman, dan catering yang diatur untuk rombongan Anda"),
            L("A route timed around the sunset", "Rute yang diatur waktunya mengikuti matahari terbenam"),
            L("Optional photographer or videographer", "Pilihan fotografer atau videografer"),
        ],
    },
    {
        "slug": "helicopter-tour",
        "name": L("Helicopter Tour", "Helicopter Tour"),
        "pic": ("padar-island", "35% 60%", "240%"),
        "duration": L("15 to 45 minutes in the air", "15 hingga 45 menit di udara"),
        "boat": L("Helicopter charter", "Sewa helikopter"),
        "type": L("Private", "Private"),
        "price": None,
        "intro": L(
            "See Komodo National Park from above: Padar's three bays, the coastline and the open sea, in a private "
            "helicopter charter timed around your schedule.",
            "Lihat Taman Nasional Komodo dari udara: tiga teluk Padar, garis pantai, dan laut lepas, dengan sewa "
            "helikopter pribadi yang diatur waktunya sesuai jadwal Anda.",
        ),
        "highlights": [
            L("Private helicopter charter for your group", "Sewa helikopter pribadi untuk rombongan Anda"),
            L("Aerial views over Padar, Komodo and the surrounding islands", "Pemandangan udara di atas Padar, Komodo, dan pulau-pulau di sekitarnya"),
            L("Flexible flight times, including sunrise and sunset", "Waktu penerbangan fleksibel, termasuk saat matahari terbit dan terbenam"),
            L("Can be combined with a fast transfer to or from the airport", "Dapat dikombinasikan dengan transfer cepat ke atau dari bandara"),
        ],
    },
]

# ---------------------------------------------------------------------------
# Home page
# ---------------------------------------------------------------------------
HOME = {
    "title": L("Komodo and Ko", "Komodo and Ko"),
    "desc": L(
        "Komodo and Ko - luxury travel concierge in Labuan Bajo. Plan & booking your private yacht charter, stays, transport and experience .",
        "Komodo and Ko - konsierge perjalanan mewah di Labuan Bajo. Rencanakan & pesan yacht charter pribadi, akomodasi, transportasi, dan pengalaman Anda.",
    ),
    "h1a": L("You Explore.", "Anda Menjelajah."),
    "h1b": L("We Handle the Rest", "Sisanya Kami yang Urus"),
    "tagline": L(
        "Yachts, accommodation, transportation, and experiences, in one place.",
        "Yacht, akomodasi, transportasi, dan pengalaman, dalam satu tempat.",
    ),
    "caption": L(
        "Padar Island, Komodo National Park<br>East Nusa Tenggara, Indonesia",
        "Pulau Padar, Taman Nasional Komodo<br>Nusa Tenggara Timur, Indonesia",
    ),
    "dragon_len": L("up to 3 m long", "panjang hingga 3 m"),
    "services_title": L("Concierge Service", "Layanan Concierge"),
    "services_p": L(
        "Everything you need for Komodo, arranged by one team.",
        "Semua yang Anda butuhkan untuk ke Komodo, diatur oleh satu tim.",
    ),
    "packages_title": L("Explore packages", "Jelajahi paket"),
    "destinations_title": L("Explore destinations", "Jelajahi destinasi"),
    "how_title": L("How it works", "Cara kerjanya"),
    "how_steps": [
        (L("Tell us your plans", "Ceritakan rencana Anda"), L(
            "Contact us via WhatsApp, DM, email or this enquiry form. Share your travel dates, number of guests and the experiences you're looking for.",
            "Hubungi kami melalui WhatsApp, DM, email, atau formulir enquiry ini. Ceritakan tanggal perjalanan, jumlah tamu, dan pengalaman yang Anda cari.",
        )),
        (L("Explore your options", "Jelajahi pilihan Anda"), L(
            "We'll recommend suitable services, experiences and itineraries based on your preferences and budget.",
            "Kami akan merekomendasikan layanan, pengalaman, dan itinerary yang sesuai dengan preferensi dan anggaran Anda.",
        )),
        (L("Receive your proposal", "Terima penawaran Anda"), L(
            "Review your personalised arrangements, pricing and itinerary before confirming.",
            "Tinjau rencana perjalanan, harga, dan itinerary yang disusun khusus untuk Anda sebelum mengonfirmasi.",
        )),
        (L("Confirm your booking", "Konfirmasi pemesanan"), L(
            "Once you're happy with the arrangements, proceed with payment to secure your booking.",
            "Setelah Anda setuju dengan rencananya, lanjutkan pembayaran untuk mengamankan pemesanan Anda.",
        )),
        (L("Enjoy the experience", "Nikmati perjalanan Anda"), L(
            "We'll coordinate your arrangements and keep you informed, so you can enjoy your journey with peace of mind.",
            "Kami akan mengoordinasikan semua rencana dan terus memberi kabar, sehingga Anda bisa menikmati perjalanan dengan tenang.",
        )),
    ],
    "why_title": L("Why choose us", "Mengapa memilih kami"),
    "why": [
        (L("Local experts", "Ahli lokal"), L(
            "We know these islands, the tides and the seasons, and we plan every route with that knowledge.",
            "Kami mengenal pulau-pulau ini, pasang surut, dan musimnya, dan setiap rute kami rencanakan berdasarkan pengetahuan tersebut.",
        )),
        (L("Trusted partner network", "Jaringan mitra terpercaya"), L(
            "We work with boats, hotels, guides and drivers we know personally and trust with our guests.",
            "Kami bekerja sama dengan kapal, hotel, pemandu, dan sopir yang kami kenal secara langsung dan kami percayai untuk melayani tamu kami.",
        )),
        (L("Time-saving convenience", "Praktis dan hemat waktu"), L(
            "One conversation instead of dozens of bookings. We handle the details while you enjoy the trip.",
            "Cukup satu percakapan, bukan puluhan pemesanan. Kami mengurus detailnya selagi Anda menikmati perjalanan.",
        )),
    ],
    "about_title": L("About Komodo and Ko", "Tentang Komodo and Ko"),
    "about_p": L(
        "We are a luxury travel concierge team for Komodo National Park and Labuan Bajo, bringing yacht, stays, transport and experiences together into one easy journey.",
        "Kami adalah tim concierge perjalanan mewah untuk Taman Nasional Komodo dan Labuan Bajo, yang menyatukan yacht, akomodasi, transportasi, dan pengalaman menjadi satu perjalanan yang mudah.",
    ),
}

# ---------------------------------------------------------------------------
# Other pages
# ---------------------------------------------------------------------------
ENQUIRY = {
    "title": L("Enquiry", "Hubungi Kami"),
    "intro": L(
        "Tell us about your trip and we will reply with ideas and a personal quote. All fields are required.",
        "Ceritakan rencana perjalanan Anda dan kami akan membalas dengan ide serta penawaran pribadi. Semua kolom wajib diisi.",
    ),
    "next_title": L("What happens next", "Langkah selanjutnya"),
    "next": [
        L("Choose to send your enquiry by WhatsApp or email.", "Pilih untuk mengirim permintaan Anda melalui WhatsApp atau email."),
        L("We reply with questions, ideas and options.", "Kami membalas dengan pertanyaan, ide, dan pilihan."),
        L("Once you are happy, we confirm and book everything.", "Setelah Anda setuju, kami mengonfirmasi dan memesan semuanya."),
    ],
    "fields": {
        "name": (L("Name", "Nama"), L("e.g. John Smith", "contoh: John Smith")),
        "phone": (L("Phone / WhatsApp number", "Nomor telepon / WhatsApp"), L("e.g. +62 812 3456 7890", "contoh: +62 812 3456 7890")),
        "email": (L("Email", "Email"), L("e.g. johnsmith@gmail.com", "contoh: johnsmith@gmail.com")),
        "dates": (L("Travel dates", "Tanggal perjalanan"), L("e.g. 1 - 7 May 2027", "cth. 1 - 7 Mei 2027")),
        "guests": (L("Number of guests", "Jumlah tamu"), L("e.g. 2", "contoh: 2")),
        "service": (L("What service are you looking for?", "Layanan apa yang Anda cari?"), ""),
        "budget": (L("How much is your budget for this trip?", "Berapa perkiraan anggaran Anda untuk perjalanan ini?"), ""),
        "special_request": (L("Special request", "Permintaan khusus"),
                             L("Anything else we should know? (optional)", "Ada hal lain yang perlu kami ketahui? (opsional)")),
    },
    "service_options": [],
    "service_detail_ph": L("Please explain and specify what you're looking for",
                            "Mohon jelaskan dan sebutkan layanan yang Anda cari"),
    "budget_options": ["Under $500", "$500 - $1,000", "$1,000 - $5,000", "$10,000 - $20,000", "$30,000 - $50,000", "$50,000+",
                        L("Don't know yet", "Belum tahu")],
    "budget_placeholder": L("Select a range", "Pilih kisaran"),
    "budget_other": L("Write your own", "Tulis sendiri"),
    "budget_other_ph": L("e.g. around $2,500", "cth. sekitar $2.500"),
    "errors": {
        "required": L("Please fill in this field.", "Mohon isi kolom ini."),
        "email": L("Please enter a valid email address, e.g. johnsmith@gmail.com.", "Mohon masukkan alamat email yang valid, contoh: johnsmith@gmail.com."),
        "phone": L("Please enter a phone number with at least 8 digits.", "Mohon masukkan nomor telepon minimal 8 digit."),
        "guests": L("Please enter a number of at least 1.", "Mohon masukkan angka minimal 1."),
    },
    "send_wa": L("Send via WhatsApp", "Kirim via WhatsApp"),
    "send_email": L("Send via Email", "Kirim via Email"),
    "send_note": L(
        "Your WhatsApp or email app will open with your enquiry ready to send.",
        "Aplikasi WhatsApp atau email Anda akan terbuka dengan pesan yang siap dikirim.",
    ),
    "sent": L(
        "Your enquiry is ready in your WhatsApp or email app. Press send there, and we will reply as soon as we can.",
        "Pesan Anda sudah siap di aplikasi WhatsApp atau email. Tekan kirim di sana, dan kami akan segera membalas.",
    ),
    "msg_intro": L("Hello Komodo and Ko, I would like to plan a trip.", "Halo Komodo and Ko, saya ingin merencanakan perjalanan."),
    "msg_subject": L("Enquiry from", "Enquiry dari"),
}

ABOUT = {
    "title": L("About Us", "Tentang Kami"),
    "lead": L(
        "Komodo and Ko is a concierge service for travellers visiting Komodo National Park and Labuan Bajo.",
        "Komodo and Ko adalah layanan concierge bagi wisatawan yang berkunjung ke Taman Nasional Komodo dan Labuan Bajo.",
    ),
    "body": [
        L("Planning a trip to Komodo usually means talking to many different people: boat operators, hotels, drivers, dive centres and guides. "
          "We bring all of that together, so you have one team to talk to and one plan to follow.",
          "Merencanakan perjalanan ke Komodo biasanya berarti berkomunikasi dengan banyak pihak: operator kapal, hotel, sopir, pusat selam, dan pemandu. "
          "Kami menyatukan semuanya, sehingga Anda cukup berbicara dengan satu tim dan mengikuti satu rencana."),
        L("We know the islands, the seasons and the people who work here, and we choose our partners carefully. "
          "Whether you are planning a honeymoon, a family holiday or a corporate event, we design the trip around you and stay with you until you are home.",
          "Kami mengenal pulau-pulaunya, musimnya, dan orang-orang yang bekerja di sini, serta memilih mitra kami dengan cermat. "
          "Baik Anda merencanakan honeymoon, liburan keluarga, maupun acara perusahaan, kami merancang perjalanan sesuai kebutuhan Anda dan mendampingi Anda hingga kembali ke rumah."),
        L("Komodo and Ko operates under PT. Mountclaire Group International. Company registration number: 1504260000353.",
          "Komodo and Ko beroperasi di bawah naungan PT. Mountclaire Group International. Nomor induk berusaha (NIB): 1504260000353."),
    ],
}

PRIVACY = {
    "title": L("Privacy Policy", "Kebijakan Privasi"),
    "sections": [
        (L("Information we collect", "Informasi yang kami kumpulkan"), L(
            "When you send an enquiry, we receive the details you share with us, such as your name, phone or WhatsApp number, email address, travel dates, number of guests, preferences and budget.",
            "Saat Anda mengirim permintaan, kami menerima data yang Anda bagikan, seperti nama, nomor telepon atau WhatsApp, alamat email, tanggal perjalanan, jumlah tamu, preferensi, dan anggaran.",
        )),
        (L("How we use it", "Cara kami menggunakannya"), L(
            "We use this information only to reply to you, plan and book your trip, and coordinate with the partners involved in your journey, such as boats, hotels and drivers.",
            "Kami menggunakan informasi ini hanya untuk membalas Anda, merencanakan dan memesan perjalanan Anda, serta berkoordinasi dengan mitra yang terlibat, seperti kapal, hotel, dan sopir.",
        )),
        (L("Sharing", "Berbagi informasi"), L(
            "We share only the details a partner needs to provide your service. We do not sell your personal information.",
            "Kami hanya membagikan data yang dibutuhkan mitra untuk memberikan layanan kepada Anda. Kami tidak menjual informasi pribadi Anda.",
        )),
        (L("Your choices", "Pilihan Anda"), L(
            "You can ask us at any time to see, correct or delete the information we hold about you by emailing hello@komodoandko.com.",
            "Anda dapat meminta kami kapan saja untuk melihat, memperbaiki, atau menghapus informasi tentang Anda dengan mengirim email ke hello@komodoandko.com.",
        )),
    ],
}

