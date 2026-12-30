from datetime import date, timedelta
from decimal import Decimal
from django.core.management.base import BaseCommand
from tours.models import (
    Destination,
    TourPackage,
    ItineraryDay,
    SpecialOffer,
    Testimonial,
    GalleryItem,
    FAQ,
)


class Command(BaseCommand):
    help = 'Seed MySQL database with curated TRAVELISTA destinations, packages, offers, gallery, FAQs, and testimonials.'

    def handle(self, *args, **options):
        today = date.today()

        destinations_data = [
            {
                'name': 'Amalfi Coast',
                'slug': 'amalfi-coast',
                'country': 'Italy',
                'region': 'Europe',
                'tagline': 'Lemon-scented cliffside terraces above emerald Tyrrhenian waters.',
                'description': (
                    'Discover pastel villages clinging to dramatic coastal limestone, private wooden Riva cruises '
                    'to Capri, candlelit trattorias tucked inside centuries-old stone vaults, and serene cliffside '
                    'villas crafted for slow Mediterranean living.'
                ),
                'image_path': 'tours/images/hero_banner.jpg',
                'best_season': 'May – October',
                'starting_price': Decimal('2890.00'),
                'is_popular': True,
                'display_order': 1,
            },
            {
                'name': 'Kyoto',
                'slug': 'kyoto',
                'country': 'Japan',
                'region': 'Asia',
                'tagline': 'Moss gardens, timber pavilions, and quiet rituals at golden dawn.',
                'description': (
                    'Step into Japan’s imperial heart through private temple dawn openings, heirloom kaiseki dining, '
                    'tranquil bamboo groves, and restored machiya ryokans scented with hinoki cypress and roasted matcha.'
                ),
                'image_path': 'tours/images/dest_kyoto.jpg',
                'best_season': 'March – May & Oct – Nov',
                'starting_price': Decimal('3150.00'),
                'is_popular': True,
                'display_order': 2,
            },
            {
                'name': 'Santorini',
                'slug': 'santorini',
                'country': 'Greece',
                'region': 'Europe',
                'tagline': 'Whitewashed caldera sanctuaries framed by Aegean sunset gold.',
                'description': (
                    'Unwind in sculpted cave suites above volcanic cliffs, sail between hidden Cycladic coves at twilight, '
                    'taste crisp Assyrtiko vintages at family vineyards, and savor barefoot luxury in Oia and Imerovigli.'
                ),
                'image_path': 'tours/images/dest_santorini.jpg',
                'best_season': 'May – October',
                'starting_price': Decimal('2490.00'),
                'is_popular': True,
                'display_order': 3,
            },
            {
                'name': 'Ubud, Bali',
                'slug': 'ubud-bali',
                'country': 'Indonesia',
                'region': 'Asia',
                'tagline': 'Emerald rice terraces, jungle infinity pools, and restorative calm.',
                'description': (
                    'Surrender to Bali’s cultural and spiritual sanctuary with sunrise walks through Tegallalang terraces, '
                    'private sound-healing sessions, Balinese botanical spa rituals, and open-air dining over misty canyons.'
                ),
                'image_path': 'tours/images/dest_bali.jpg',
                'best_season': 'April – October',
                'starting_price': Decimal('1850.00'),
                'is_popular': True,
                'display_order': 4,
            },
            {
                'name': 'Patagonia',
                'slug': 'patagonia',
                'country': 'Chile',
                'region': 'South America',
                'tagline': 'Granite spires and mirror glacial lakes at the edge of the world.',
                'description': (
                    'Venture into Torres del Paine with expert naturalist guides, returning each evening to design-forward '
                    'wilderness lodges featuring panoramic glass lounges, wood-fired Patagonian cuisine, and lakeside saunas.'
                ),
                'image_path': 'tours/images/dest_patagonia.jpg',
                'best_season': 'November – March',
                'starting_price': Decimal('3690.00'),
                'is_popular': True,
                'display_order': 5,
            },
            {
                'name': 'Mallorca',
                'slug': 'mallorca',
                'country': 'Spain',
                'region': 'Europe',
                'tagline': 'Sunlit Tramuntana estates, olive groves, and hidden turquoise coves.',
                'description': (
                    'Stay in restored limestone fincas overlooking misty coastal ridges, cycle through ancient citrus valleys, '
                    'enjoy farm-to-table tasting menus, and discover timeless Mediterranean elegance without the crowds.'
                ),
                'image_path': 'tours/images/about_story.jpg',
                'best_season': 'April – October',
                'starting_price': Decimal('2190.00'),
                'is_popular': True,
                'display_order': 6,
            },
        ]

        destinations = {}
        for d in destinations_data:
            obj, _ = Destination.objects.update_or_create(slug=d['slug'], defaults=d)
            destinations[d['slug']] = obj

        packages_data = [
            {
                'slug': 'amalfi-coast-grand-coastal-escape',
                'title': 'Amalfi Coast Grand Coastal Escape',
                'destination': destinations['amalfi-coast'],
                'category': 'coastal',
                'short_description': 'Seven unhurried days of cliffside villas, private Capri yachting, Ravello gardens, and artisanal Italian gastronomy.',
                'overview': (
                    'Crafted for lovers of timeless coastal glamour, this signature itinerary winds along Italy’s most dramatic '
                    'shoreline. Wake to golden Mediterranean sun from a five-star cliffside terrace in Positano, drift past '
                    'Capri’s Faraglioni rocks aboard a classic wooden boat, learn heirloom pasta recipes inside a hillside '
                    'lemon grove, and watch twilight soften the domes of Amalfi over vintage wines.'
                ),
                'image_path': 'tours/images/hero_banner.jpg',
                'gallery_paths': 'tours/images/about_story.jpg,tours/images/dest_santorini.jpg',
                'price': Decimal('3450.00'),
                'discount_percent': 15,
                'duration_days': 7,
                'duration_nights': 6,
                'group_size': 'Up to 10 Guests',
                'difficulty_level': 'Easy',
                'departure_city': 'Naples International Airport (NAP)',
                'departure_details': (
                    'Complimentary private Mercedes sedan meet-and-greet at Naples Airport (NAP) or Napoli Centrale station. '
                    'Check-in opens at 15:00 with a chilled welcome aperitivo on the terrace. Return transfer scheduled 4 hours prior to departure.'
                ),
                'travel_dates': 'May 10, 2027, Jun 07, 2027, Jul 12, 2027, Sep 13, 2027, Oct 04, 2027',
                'next_departure_date': date(2027, 5, 10),
                'accommodation': '6 Nights at 5-Star Cliffside Boutique Hotels — Villa San Lorenzo (Positano) & Palazzo Belvedere (Ravello), Sea-View Deluxe Suites.',
                'transportation': 'Private chauffeur-driven Mercedes V-Class along the Amalfi Drive, private wooden boat charter to Capri, and fast ferry transfers.',
                'meals': 'Daily Artisan Breakfast, 3 Curated Multi-Course Lunches, 2 Candlelit Tasting Dinners',
                'activities': (
                    'Full-day private Riva-style boat excursion around Capri & the Blue Grotto\n'
                    'Guided stroll through Villa Cimbrone & Villa Rufolo cliff gardens in Ravello\n'
                    'Private lemon-grove cooking masterclass & farm-to-table luncheon\n'
                    'Sunset wine tasting at a centuries-old volcanic vineyard near Vesuvius\n'
                    'After-hours guided heritage walk in Amalfi’s historic paper mill valley'
                ),
                'inclusions': (
                    '6 nights luxury sea-view boutique accommodation with daily breakfast\n'
                    'Round-trip private airport transfers from Naples (NAP)\n'
                    'Full-day private boat charter to Capri with skipper and refreshments\n'
                    'All guided cultural excursions, vineyard tastings & entry tickets\n'
                    'Private cooking class with local culinary host & recipe booklet\n'
                    '24/7 TRAVELISTA dedicated concierge & local English-speaking host'
                ),
                'exclusions': (
                    'International flights to and from Naples, Italy\n'
                    'Personal travel and medical insurance\n'
                    'Municipal tourist city tax payable directly at hotels\n'
                    'Optional private helicopter transfers & spa treatments\n'
                    'Lunches, dinners and beverages not explicitly listed above'
                ),
                'total_seats': 14,
                'available_seats': 6,
                'rating': Decimal('4.96'),
                'review_count': 68,
                'offer_badge': 'Save 15% · Early Season',
                'is_featured': True,
                'is_special_offer': True,
                'itinerary': [
                    (1, 'Arrival in Positano & Terrace Aperitivo', 'Private coastal transfer from Naples to your cliffside sanctuary. Settle into your sea-view suite before sunset cocktails and a welcome dinner overlooking the Tyrrhenian Sea.', 'Dinner', 'Villa San Lorenzo, Positano'),
                    (2, 'Positano Lanes & Lemon Grove Gastronomy', 'Morning walk through bougainvillea-draped lanes and independent boutiques, followed by a private cooking class harvesting Sorrento lemons and crafting handmade scialatielli pasta.', 'Breakfast, Lunch', 'Villa San Lorenzo, Positano'),
                    (3, 'Private Yacht Day to Capri & Faraglioni', 'Board your classic wooden boat to circle Capri’s dramatic sea arches, swim in emerald coves, and enjoy leisurely time in Piazzetta and the Gardens of Augustus.', 'Breakfast, Lunch', 'Villa San Lorenzo, Positano'),
                    (4, 'Scenic Drive to Amalfi & Valley of the Mills', 'Journey along the storied coastal road to Amalfi. Tour the glittering Arab-Norman cathedral and trace centuries-old artisan paper-making traditions in a shaded ravine.', 'Breakfast', 'Palazzo Belvedere, Ravello'),
                    (5, 'Ravello Gardens & Private Concert Evening', 'Explore the sky-high terraces of Villa Cimbrone before an intimate afternoon at leisure by the infinity pool. Evening reserved for a chamber music recital and cellar dinner.', 'Breakfast, Dinner', 'Palazzo Belvedere, Ravello'),
                    (6, 'Mount Vesuvius Vineyard & Coastal Farewell', 'Travel inland for a sommelier-led tasting of rare Lacryma Christi vintages amidst volcanic slopes, returning for a relaxed final sunset over the coast.', 'Breakfast, Lunch', 'Palazzo Belvedere, Ravello'),
                    (7, 'Farewell Espresso & Naples Departure', 'Enjoy a lingering final breakfast on the limestone terrace before your private chauffeur escorts you comfortably to Naples Airport.', 'Breakfast', 'Departure Day'),
                ],
            },
            {
                'slug': 'kyoto-imperial-serenity-retreat',
                'title': 'Kyoto Imperial Serenity Retreat',
                'destination': destinations['kyoto'],
                'category': 'cultural',
                'short_description': 'Eight poetic days exploring private dawn temples, hinoki ryokans, matcha ceremonies, and autumn-lit bamboo gardens.',
                'overview': (
                    'Designed for travelers seeking quiet wonder and deep cultural grace, this journey reveals a Kyoto rarely '
                    'glimpsed by daytime crowds. Enter revered Zen sanctuaries before the gates open, soak in cedar-scented '
                    'onsen waters, share private tea rituals with a master host, and dine on seasonal kaiseki artistry.'
                ),
                'image_path': 'tours/images/dest_kyoto.jpg',
                'gallery_paths': 'tours/images/dest_bali.jpg,tours/images/about_story.jpg',
                'price': Decimal('3790.00'),
                'discount_percent': 12,
                'duration_days': 8,
                'duration_nights': 7,
                'group_size': 'Up to 8 Guests',
                'difficulty_level': 'Easy',
                'departure_city': 'Kansai International Airport (KIX) / Kyoto Station',
                'departure_details': (
                    'Private airport meet-and-greet at Kansai (KIX) or Kyoto Shinkansen platform with dedicated luggage forwarding '
                    'straight to your ryokan suite. Welcome matcha & seasonal wagashi upon arrival.'
                ),
                'travel_dates': 'Apr 04, 2027, May 16, 2027, Oct 17, 2027, Nov 07, 2027',
                'next_departure_date': date(2027, 4, 4),
                'accommodation': '7 Nights — 4 Nights Luxury Garden Hotel in Higashiyama & 3 Nights Private Onsen Machiya Ryokan in Arashiyama.',
                'transportation': 'Private executive hybrid sedan with local chauffeur, scenic Sagano romantic rail, and seamless luggage courier service.',
                'meals': 'Daily Japanese or Western Breakfast, 2 Private Kaiseki Dinners, 1 Traditional Tea Ceremony',
                'activities': (
                    'Before-hours private entrance to a historic Zen moss temple & stone garden\n'
                    'Private matcha tea ceremony hosted by an Urasenke tea master\n'
                    'Early-morning guided walk through Arashiyama bamboo grove & river valley\n'
                    'Artisan calligraphy, gold-leaf workshop, and Nishiki culinary stroll\n'
                    'Day excursion to Nara’s ancient cedar forest shrines and Uji tea estates'
                ),
                'inclusions': (
                    '7 nights boutique hotel & traditional luxury ryokan stays\n'
                    'Private airport transfers from Kansai (KIX) & door-to-door luggage service\n'
                    'All temple admissions including exclusive early-access Zen entry\n'
                    'Expert bilingual cultural historian throughout guided days\n'
                    'Daily breakfasts, 2 multi-course kaiseki dinners & tea ceremony\n'
                    'Pocket Wi-Fi device & 24/7 TRAVELISTA Japan concierge support'
                ),
                'exclusions': (
                    'International airfare to Japan\n'
                    'Travel insurance and optional JR regional rail upgrades\n'
                    'Personal shopping, kimono rentals & additional spa bookings\n'
                    'Beverages and meals outside the specified itinerary'
                ),
                'total_seats': 10,
                'available_seats': 3,
                'rating': Decimal('4.98'),
                'review_count': 52,
                'offer_badge': 'Only 3 Seats Left',
                'is_featured': True,
                'is_special_offer': True,
                'itinerary': [
                    (1, 'Welcome to Kyoto & Evening Lantern Walk', 'Arrive in Kyoto via private transfer, check into your Higashiyama sanctuary, and enjoy a serene dusk stroll along stone-paved Gion lanes.', 'Dinner', 'Higashiyama Garden House'),
                    (2, 'Dawn Zen Temple & Moss Garden Immersion', 'Enter a celebrated Zen sanctuary before public hours for silent meditation and garden photography, followed by artisanal tofu lunch.', 'Breakfast, Lunch', 'Higashiyama Garden House'),
                    (3, 'Tea Mastery & Nishiki Culinary Heritage', 'Participate in a private tea ceremony in a historic wooden townhouse, then taste Kyoto pickles, yuba, and roasted teas at Nishiki Market.', 'Breakfast', 'Higashiyama Garden House'),
                    (4, 'Uji Green Tea Hills & Nara Cedar Shrines', 'Journey south to family-run Uji tea plantations for ceremonial tastings and wander tranquil shrine paths framed by ancient lanterns in Nara.', 'Breakfast', 'Higashiyama Garden House'),
                    (5, 'Transfer to Arashiyama Private Ryokan', 'Relocate beside the Katsura River. Walk through silent bamboo groves at sunset and soak in your suite’s steaming cedar onsen.', 'Breakfast, Dinner', 'Arashiyama Kiri Ryokan'),
                    (6, 'Philosopher’s Path & Craftsmanship Studio', 'Meet a fourth-generation gold-leaf and textile artisan before exploring canal-side pavilions bathed in soft afternoon light.', 'Breakfast', 'Arashiyama Kiri Ryokan'),
                    (7, 'Fushimi Inari Dawn & Farewell Kaiseki', 'Climb quiet forested vermilion gates early, enjoy free afternoon spa hours, and toast your journey with a ten-course seasonal kaiseki feast.', 'Breakfast, Dinner', 'Arashiyama Kiri Ryokan'),
                    (8, 'Morning Mist & Departure', 'Savor your final morning breakfast overlooking the koi pond before your private transfer to Kyoto Station or Kansai Airport.', 'Breakfast', 'Departure Day'),
                ],
            },
            {
                'slug': 'santorini-caldera-honeymoon-collection',
                'title': 'Santorini Caldera Honeymoon Collection',
                'destination': destinations['santorini'],
                'category': 'honeymoon',
                'short_description': 'Six luminous days of infinity cave suites, private sunset catamaran sailing, and cliff-edge candlelit dining.',
                'overview': (
                    'Carved into sunlit volcanic cliffs above the deep Aegean Sea, this romantic retreat pairs understated '
                    'Cycladic minimalism with bespoke hospitality. Enjoy breakfasts delivered to your private plunge-pool '
                    'terrace, sail along crimson beaches and hot springs, and unwind to endless horizon sunsets in Oia.'
                ),
                'image_path': 'tours/images/dest_santorini.jpg',
                'gallery_paths': 'tours/images/hero_banner.jpg,tours/images/about_story.jpg',
                'price': Decimal('2890.00'),
                'discount_percent': 18,
                'duration_days': 6,
                'duration_nights': 5,
                'group_size': 'Private Couple / Up to 8',
                'difficulty_level': 'Easy',
                'departure_city': 'Santorini Airport (JTR) or Athinios Port',
                'departure_details': (
                    'Private VIP chauffeur pickup from Santorini (JTR) Airport or ferry terminal with express porterage directly to your Oia cliff suite.'
                ),
                'travel_dates': 'May 03, 2027, Jun 14, 2027, Jul 19, 2027, Sep 06, 2027, Oct 11, 2027',
                'next_departure_date': date(2027, 5, 3),
                'accommodation': '5 Nights at 5-Star Caldera Cave Suite Resort in Oia with private heated plunge pool & uninterrupted sunset views.',
                'transportation': 'Private chauffeured Mercedes transfers across the island plus private luxury Lagoon sailing catamaran.',
                'meals': 'Daily Champagne Floating/Terrace Breakfast, 1 Yacht BBQ Lunch, 1 Private Candlelit Caldera Dinner',
                'activities': (
                    'Private sunset catamaran cruise with volcanic hot springs & gourmet BBQ\n'
                    'Sommelier-led Assyrtiko wine tasting at three cliffside Cycladic estates\n'
                    'Guided walk from Fira to Oia along the panoramic caldera rim trail\n'
                    'Private couples portrait session at golden hour in whitewashed alleys\n'
                    'Visit to ancient Akrotiri excavations & picturesque Pyrgos village'
                ),
                'inclusions': (
                    '5 nights caldera-view luxury suite with private heated plunge pool\n'
                    'Round-trip private airport/port transfers in Santorini\n'
                    'Private sunset catamaran cruise with snorkeling gear & Greek lunch\n'
                    '3-estate boutique vineyard tasting experience\n'
                    'One private romantic rooftop dinner with Aegean pairing wines\n'
                    'Dedicated TRAVELISTA island host & dining reservations'
                ),
                'exclusions': (
                    'Flights or ferries to Santorini\n'
                    'Travel insurance & climate resilience fee paid on check-out\n'
                    'Optional yacht upgrades or helicopter transfers\n'
                    'Meals and personal expenses not mentioned in inclusions'
                ),
                'total_seats': 12,
                'available_seats': 8,
                'rating': Decimal('4.95'),
                'review_count': 91,
                'offer_badge': 'Save 18% · Honeymoon Edit',
                'is_featured': True,
                'is_special_offer': True,
                'itinerary': [
                    (1, 'Arrival in Oia & Caldera Sunset', 'Private arrival transfer to your limewashed cave suite. Relax by your plunge pool with chilled Greek sparkling wine as dusk paints the caldera gold.', 'Breakfast', 'Oia Horizon Suites'),
                    (2, 'Cliffside Walk & Ancient Akrotiri', 'Morning panoramic stroll past blue-domed chapels followed by a private historian tour of the preserved Bronze Age city of Akrotiri.', 'Breakfast', 'Oia Horizon Suites'),
                    (3, 'Private Sunset Catamaran Voyage', 'Set sail across translucent Aegean waters past Red Beach and White Beach, pause at sulfur hot springs, and feast on freshly grilled Mediterranean fare.', 'Breakfast, Lunch', 'Oia Horizon Suites'),
                    (4, 'Volcanic Vineyards & Pyrgos Village', 'Sample mineral-rich Assyrtiko and sweet Vinsanto wines at family estates perched above the sea, ending with twilight views in hilltop Pyrgos.', 'Breakfast', 'Oia Horizon Suites'),
                    (5, 'Golden Hour Leisure & Candlelit Dinner', 'Spend a slow morning with optional spa treatments before an intimate sunset dinner reserved exclusively for your table overlooking the water.', 'Breakfast, Dinner', 'Oia Horizon Suites'),
                    (6, 'Morning Horizon & Departure', 'One last terrace breakfast gazing over the calm caldera before your private driver escorts you to Santorini Airport.', 'Breakfast', 'Departure Day'),
                ],
            },
            {
                'slug': 'ubud-bali-emerald-sanctuary-wellness',
                'title': 'Ubud Bali Emerald Sanctuary & Wellness',
                'destination': destinations['ubud-bali'],
                'category': 'wellness',
                'short_description': 'Seven restorative nights above emerald rice valleys with holistic spa rituals, temple blessings, and organic cuisine.',
                'overview': (
                    'Reconnect with rhythm and stillness inside Ubud’s lush jungle highland. Wake to birdsong across sculpted '
                    'rice terraces, dip into heated dark-stone infinity pools at sunrise, explore sacred water temples with '
                    'local spiritual guides, and nourish body and mind with Balinese herbal cuisine.'
                ),
                'image_path': 'tours/images/dest_bali.jpg',
                'gallery_paths': 'tours/images/dest_kyoto.jpg,tours/images/about_story.jpg',
                'price': Decimal('2190.00'),
                'discount_percent': 20,
                'duration_days': 7,
                'duration_nights': 6,
                'group_size': 'Up to 12 Guests',
                'difficulty_level': 'Easy',
                'departure_city': 'Ngurah Rai International Airport, Denpasar (DPS)',
                'departure_details': (
                    'VIP fast-track arrival concierge at Denpasar Airport (DPS) followed by a private scenic drive (approx. 75 mins) '
                    'north into Ubud’s cool hillside sanctuary.'
                ),
                'travel_dates': 'Apr 12, 2027, May 24, 2027, Jun 21, 2027, Aug 16, 2027, Sep 20, 2027',
                'next_departure_date': date(2027, 4, 12),
                'accommodation': '6 Nights at 5-Star Private Pool Jungle Villa Resort overlooking Tegallalang & Ayung River valley.',
                'transportation': 'Private air-conditioned SUV with English-speaking Balinese driver-guide throughout the retreat.',
                'meals': 'Daily Organic Tropical Breakfast, 2 Wellness Tasting Lunches, 2 Jungle Pavilion Dinners',
                'activities': (
                    'Sunrise private walk along Tegallalang emerald rice terraces\n'
                    'Sacred water purification ritual at Tirta Empul temple with local priest\n'
                    'Two 90-minute signature Balinese botanical spa & flower-bath treatments\n'
                    'Morning vinyasa yoga & Tibetan singing-bowl sound healing pavilion session\n'
                    'Organic Balinese spice garden tour & farm-to-table cooking experience'
                ),
                'inclusions': (
                    '6 nights luxury jungle infinity-pool villa accommodation\n'
                    'VIP airport fast-track & round-trip private Denpasar transfers\n'
                    'Daily organic breakfasts, 2 lunches & 2 candlelit dinners\n'
                    'Two 90-minute holistic spa therapies & daily morning yoga\n'
                    'Private cultural guide, temple sarongs, offerings & entrance fees\n'
                    '24/7 TRAVELISTA Bali guest care'
                ),
                'exclusions': (
                    'International flights to Bali (DPS) & visa-on-arrival fee\n'
                    'Travel insurance & Bali environmental tourist levy\n'
                    'Optional private helicopter rides or extra wellness treatments\n'
                    'Alcoholic beverages & meals not listed above'
                ),
                'total_seats': 16,
                'available_seats': 9,
                'rating': Decimal('4.94'),
                'review_count': 74,
                'offer_badge': 'Save 20% · Best Value',
                'is_featured': True,
                'is_special_offer': True,
                'itinerary': [
                    (1, 'Jungle Arrival & Herbal Welcome', 'Private drive from Denpasar into Ubud’s emerald hills. Check into your infinity-pool villa and ease into island time with warm ginger tea and dinner.', 'Dinner', 'Surya Valley Sanctuary'),
                    (2, 'Sunrise Rice Terraces & Morning Flow', 'Beat the morning warmth with a guided sunrise walk through sculpted rice paddies, followed by yoga and a wholesome farm breakfast.', 'Breakfast', 'Surya Valley Sanctuary'),
                    (3, 'Tirta Empul Blessing & Artisan Villages', 'Experience a respectful purification ritual at a sacred spring temple, then meet woodcarvers and traditional silver artisans in nearby hamlets.', 'Breakfast, Lunch', 'Surya Valley Sanctuary'),
                    (4, 'Botanical Spa & Sound Healing', 'A full restorative day featuring your first 90-minute Balinese massage, fragrant frangipani bath, and evening singing-bowl meditation.', 'Breakfast', 'Surya Valley Sanctuary'),
                    (5, 'Spice Garden Cooking & Ubud Palace', 'Gather turmeric, lemongrass, and galangal from organic hillside beds to craft classic dishes, followed by afternoon art galleries in Ubud.', 'Breakfast, Lunch', 'Surya Valley Sanctuary'),
                    (6, 'Ayung Gorge Calm & Farewell Lantern Dinner', 'Enjoy morning stillness, your second signature spa therapy, and a lantern-lit tasting dinner suspended above the misty jungle ravine.', 'Breakfast, Dinner', 'Surya Valley Sanctuary'),
                    (7, 'Slow Morning & Airport Transfer', 'Linger over fresh tropical fruit and Balinese coffee by your pool before your private driver escorts you back to DPS Airport.', 'Breakfast', 'Departure Day'),
                ],
            },
            {
                'slug': 'patagonia-granite-towers-expedition',
                'title': 'Patagonia Granite Towers Expedition',
                'destination': destinations['patagonia'],
                'category': 'adventure',
                'short_description': 'Nine awe-inspiring days amid Torres del Paine’s glacial lakes, guided mountain trails, and refined wilderness lodges.',
                'overview': (
                    'Where untamed southern wilderness meets architectural warmth, our Patagonia expedition leads you across '
                    'turquoise lakes, wind-sculpted lenga forests, and granite amphitheaters. Trek with certified naturalist '
                    'guides by day and return to crackling fires, wood-fired Patagonian cuisine, and lakeside saunas at dusk.'
                ),
                'image_path': 'tours/images/dest_patagonia.jpg',
                'gallery_paths': 'tours/images/hero_banner.jpg,tours/images/dest_kyoto.jpg',
                'price': Decimal('4290.00'),
                'discount_percent': 10,
                'duration_days': 9,
                'duration_nights': 8,
                'group_size': 'Up to 10 Guests',
                'difficulty_level': 'Moderate',
                'departure_city': 'Puerto Natales (PNT) / Punta Arenas (PUQ)',
                'departure_details': (
                    'Scheduled private overland transfer from Puerto Natales Airport (2 hrs) or Punta Arenas Airport (4.5 hrs) '
                    'through sweeping Patagonian steppe straight to Torres del Paine.'
                ),
                'travel_dates': 'Nov 14, 2027, Dec 05, 2027, Jan 16, 2028, Feb 20, 2028',
                'next_departure_date': date(2027, 11, 14),
                'accommodation': '8 Nights All-Inclusive Luxury Wilderness Lodge overlooking Lake Pehoé & the Cuernos del Paine massif.',
                'transportation': 'Private 4x4 expedition vans inside Torres del Paine National Park plus Lake Grey glacier catamaran.',
                'meals': 'Full Board — Gourmet Breakfast, Trail Picnic Lunch & 3-Course Fire-Cooked Dinners with Chilean Wines',
                'activities': (
                    'Guided sunrise trek to Base Las Torres glacial lagoon\n'
                    'Navigation cruise aboard Grey Glacier catamaran amidst sculpted blue icebergs\n'
                    'Private wildlife tracking for guanacos, Andean condors, and wild pumas\n'
                    'French Valley viewpoint hike through ancient southern beech forests\n'
                    'Evening wood-fired sauna, cold lake plunge & Chilean wine cellar tasting'
                ),
                'inclusions': (
                    '8 nights luxury wilderness lodge with panoramic mountain views\n'
                    'All meals, picnic trail provisions & selected Chilean fine wines\n'
                    'Certified bilingual naturalist guides & small-group trekking support\n'
                    'All national park permits & Grey Glacier navigation tickets\n'
                    'Round-trip private transfers from Puerto Natales Airport\n'
                    'Trekking poles, thermal flasks & 24/7 emergency satellite support'
                ),
                'exclusions': (
                    'International and domestic flights to Chile / Puerto Natales\n'
                    'Comprehensive adventure & evacuation travel insurance\n'
                    'Personal hiking boots and technical outer-layer apparel\n'
                    'Optional private horseback excursions & spa massages'
                ),
                'total_seats': 12,
                'available_seats': 4,
                'rating': Decimal('4.99'),
                'review_count': 41,
                'offer_badge': 'Limited Departure',
                'is_featured': True,
                'is_special_offer': False,
                'itinerary': [
                    (1, 'Arrival across the Patagonian Steppe', 'Meet your guide at Puerto Natales and drive through vast grasslands to your lakeside lodge facing the glowing Paine massif.', 'Dinner', 'Lago Emerald Wilderness Lodge'),
                    (2, 'Sunrise Lake Pehoé & Condor Ridge', 'Easy acclimatization hike along emerald shorelines and high ridges frequented by soaring Andean condors.', 'Breakfast, Lunch, Dinner', 'Lago Emerald Wilderness Lodge'),
                    (3, 'French Valley Amphitheater Trek', 'Cross turquoise Lake Pehoé by catamaran to hike beneath hanging glaciers and dramatic vertical granite walls.', 'Breakfast, Lunch, Dinner', 'Lago Emerald Wilderness Lodge'),
                    (4, 'Grey Glacier Iceberg Navigation', 'Board an expedition boat directly facing the towering blue wall of Grey Glacier, with time for lakeside photography.', 'Breakfast, Lunch, Dinner', 'Lago Emerald Wilderness Lodge'),
                    (5, 'Dawn Wildlife Safari & Rest Afternoon', 'Early naturalist drive tracking guanacos and elusive pumas in quiet park corridors; afternoon sauna and hydrotherapy soak.', 'Breakfast, Lunch, Dinner', 'Lago Emerald Wilderness Lodge'),
                    (6, 'Signature Base Las Torres Ascent', 'Full-day guided trek through Ascencio Valley up to the iconic emerald mirror tarn directly beneath the three granite towers.', 'Breakfast, Lunch, Dinner', 'Lago Emerald Wilderness Lodge'),
                    (7, 'Estancia Heritage & Chilean Wine Night', 'Visit a historic Patagonian sheep estancia, meet local gauchos, and celebrate with wood-fired lamb and Carménère reserves.', 'Breakfast, Lunch, Dinner', 'Lago Emerald Wilderness Lodge'),
                    (8, 'Lenga Forest Walk & Quiet Reflection', 'Morning stroll to hidden waterfalls and farewell tasting dinner overlooking the mountains at twilight.', 'Breakfast, Lunch, Dinner', 'Lago Emerald Wilderness Lodge'),
                    (9, 'Morning Departure', 'Final coffee by the hearth before your private scenic transfer back to Puerto Natales Airport.', 'Breakfast', 'Departure Day'),
                ],
            },
            {
                'slug': 'mallorca-tramuntana-finca-retreat',
                'title': 'Mallorca Tramuntana Finca Retreat',
                'destination': destinations['mallorca'],
                'category': 'luxury',
                'short_description': 'Five sunlit days in a restored limestone mountain estate with olive-oil harvests, coastal drives, and vineyard dinners.',
                'overview': (
                    'Discover the quiet soul of Mallorca high in the UNESCO-listed Serra de Tramuntana. Sleep within thick '
                    'golden limestone walls surrounded by ancient olive trees, sip estate espresso overlooking misty sea ridges, '
                    'and wander artist villages like Deià and Valldemossa at an unhurried Mediterranean pace.'
                ),
                'image_path': 'tours/images/about_story.jpg',
                'gallery_paths': 'tours/images/hero_banner.jpg,tours/images/dest_santorini.jpg',
                'price': Decimal('2490.00'),
                'discount_percent': 14,
                'duration_days': 5,
                'duration_nights': 4,
                'group_size': 'Up to 10 Guests',
                'difficulty_level': 'Easy',
                'departure_city': 'Palma de Mallorca Airport (PMI)',
                'departure_details': (
                    'Private transfer directly from Palma de Mallorca Airport (PMI) into the pine-clad hills of Deià (approx. 40 mins).'
                ),
                'travel_dates': 'May 19, 2027, Jun 24, 2027, Sep 16, 2027, Oct 14, 2027',
                'next_departure_date': date(2027, 5, 19),
                'accommodation': '4 Nights at 5-Star Restored 17th-Century Limestone Finca Estate in Deià with heated valley pool.',
                'transportation': 'Private luxury SUV chauffeur for all island drives plus classic wooden llaut coastal charter.',
                'meals': 'Daily Estate Farm Breakfast, 2 Vineyard Lunches, 1 Candlelit Olive Grove Dinner',
                'activities': (
                    'Private afternoon sail along hidden turquoise calas in a traditional wooden llaut\n'
                    'Guided stone-path stroll between artist villages of Deià & Sóller\n'
                    'Estate olive-oil pressing tasting & organic orange-grove tour\n'
                    'Private architectural heritage tour of historic Palma Old Town\n'
                    'Al-fresco chef tasting menu beneath century-old olive trees'
                ),
                'inclusions': (
                    '4 nights historic limestone finca suite with daily estate breakfast\n'
                    'Private round-trip Palma Airport (PMI) transfers\n'
                    'Half-day traditional wooden boat charter along the northern coast\n'
                    'All private cultural guides, olive-oil & vineyard tastings\n'
                    'One candlelit farm-to-table tasting dinner with island wines\n'
                    '24/7 TRAVELISTA Mediterranean concierge'
                ),
                'exclusions': (
                    'Flights to and from Palma de Mallorca (PMI)\n'
                    'Travel insurance & Balearic sustainable tourism tax\n'
                    'Optional private e-bike rentals & spa massages\n'
                    'Meals and drinks not specified above'
                ),
                'total_seats': 12,
                'available_seats': 7,
                'rating': Decimal('4.93'),
                'review_count': 46,
                'offer_badge': 'Save 14% · Editor’s Pick',
                'is_featured': True,
                'is_special_offer': True,
                'itinerary': [
                    (1, 'Arrival at the Limestone Finca', 'Arrive from Palma into the scented pine hills of Deià. Enjoy warm almond cake, espresso on the terrace, and golden sea views.', 'Breakfast', 'Finca Olivar Deià'),
                    (2, 'Olive Harvest & Sóller Citrus Valley', 'Tour a family mill for artisanal olive-oil tastings, then ride the vintage wooden tram down to Port de Sóller for waterfront seafood.', 'Breakfast, Lunch', 'Finca Olivar Deià'),
                    (3, 'Wooden Llaut Charter & Hidden Coves', 'Spend the afternoon drifting along dramatic limestone cliffs, swimming in glass-clear coves inaccessible by road.', 'Breakfast', 'Finca Olivar Deià'),
                    (4, 'Palma Old Town & Olive Grove Dinner', 'Private historian walk through Palma’s gothic cathedral and serene courtyards, returning for a twilight tasting dinner among illuminated olive trees.', 'Breakfast, Dinner', 'Finca Olivar Deià'),
                    (5, 'Morning Horizon & Departure', 'Unwind with one last terrace breakfast gazing over misty mountains before your chauffeur transfers you to PMI Airport.', 'Breakfast', 'Departure Day'),
                ],
            },
        ]

        created_packages = {}
        for p in packages_data:
            itinerary = p.pop('itinerary')
            pkg, _ = TourPackage.objects.update_or_create(slug=p['slug'], defaults=p)
            created_packages[pkg.slug] = pkg
            # Sync itinerary days cleanly
            pkg.itinerary_days.all().delete()
            for day_num, title, desc, meals_inc, acc_note in itinerary:
                ItineraryDay.objects.create(
                    package=pkg,
                    day_number=day_num,
                    title=title,
                    description=desc,
                    meals_included=meals_inc,
                    accommodation_note=acc_note,
                )

        offers_data = [
            {
                'title': 'Early Horizon Privilege',
                'subtitle': 'Reserve 2027 departures before season close for extra savings.',
                'badge_text': 'Member Privilege',
                'promo_code': 'GOLD10',
                'discount_percent': 10,
                'discount_label': 'Extra 10% Off Any Journey',
                'valid_until': today + timedelta(days=180),
                'description': 'Apply code GOLD10 during checkout to receive an additional 10% privilege on top of already discounted seasonal package fares across all six signature destinations.',
                'image_path': 'tours/images/hero_banner.jpg',
                'package': None,
                'is_active': True,
            },
            {
                'title': 'Santorini Honeymoon Toast',
                'subtitle': 'Private sunset catamaran upgrade plus exclusive savings.',
                'badge_text': 'Couples Edit',
                'promo_code': 'AEGEAN12',
                'discount_percent': 12,
                'discount_label': 'Extra 12% Off Santorini',
                'valid_until': today + timedelta(days=150),
                'description': 'Celebrate love above the Aegean caldera. Enter AEGEAN12 when reserving the Santorini Caldera Honeymoon Collection to unlock an additional 12% off your private plunge-pool suite.',
                'image_path': 'tours/images/dest_santorini.jpg',
                'package': created_packages['santorini-caldera-honeymoon-collection'],
                'is_active': True,
            },
            {
                'title': 'Bali Renewal Season',
                'subtitle': 'Restore balance amidst Ubud’s emerald jungle sanctuaries.',
                'badge_text': 'Wellness Offer',
                'promo_code': 'SERENE8',
                'discount_percent': 8,
                'discount_label': 'Extra 8% Off Bali Retreat',
                'valid_until': today + timedelta(days=200),
                'description': 'Book the Ubud Bali Emerald Sanctuary & Wellness escape with code SERENE8 for an extra 8% savings alongside two complimentary signature botanical spa rituals.',
                'image_path': 'tours/images/dest_bali.jpg',
                'package': created_packages['ubud-bali-emerald-sanctuary-wellness'],
                'is_active': True,
            },
        ]
        for o in offers_data:
            SpecialOffer.objects.update_or_create(promo_code=o['promo_code'], defaults=o)

        testimonials_data = [
            {
                'name': 'Eleanor & Julian Vance',
                'location': 'London, United Kingdom',
                'trip_title': 'Amalfi Coast Grand Coastal Escape',
                'rating': 5,
                'quote': 'Every transition felt invisible and effortless. From our private boat gliding past Capri at golden hour to the quiet lemon-grove luncheon in Ravello, TRAVELISTA curated the single finest week we have ever spent abroad.',
                'travel_month': 'September 2026',
                'display_order': 1,
            },
            {
                'name': 'Priya Nair',
                'location': 'Bengaluru, India',
                'trip_title': 'Kyoto Imperial Serenity Retreat',
                'rating': 5,
                'quote': 'Standing inside a misty Zen garden before sunrise with zero crowds moved me to tears. Our ryokan smelled of warm cedar, the concierge checked in quietly every morning, and the kaiseki dinners were unforgettable art.',
                'travel_month': 'October 2026',
                'display_order': 2,
            },
            {
                'name': 'Marcus & Clara Lindqvist',
                'location': 'Stockholm, Sweden',
                'trip_title': 'Santorini Caldera Honeymoon Collection',
                'rating': 5,
                'quote': 'Waking up to Aegean light shimmering across our private plunge pool felt unreal. Every restaurant table had the finest corner view without us lifting a finger. Pure understated luxury from start to finish.',
                'travel_month': 'June 2026',
                'display_order': 3,
            },
            {
                'name': 'Hannah Morales',
                'location': 'Toronto, Canada',
                'trip_title': 'Patagonia Granite Towers Expedition',
                'rating': 5,
                'quote': 'Hiking to the base of Torres del Paine at dawn and returning to a glowing fireplace, Chilean Carménère, and a lakeside sauna was the ultimate contrast of wild adventure and restorative comfort.',
                'travel_month': 'November 2026',
                'display_order': 4,
            },
            {
                'name': 'Aarav Mehta',
                'location': 'Mumbai, India',
                'trip_title': 'Ubud Bali Emerald Sanctuary & Wellness',
                'rating': 5,
                'quote': 'I came exhausted and left feeling ten years lighter. The morning walk over quiet rice terraces, the sacred temple blessing, and our jungle villa overlooking the mist exceeded every single expectation.',
                'travel_month': 'August 2026',
                'display_order': 5,
            },
            {
                'name': 'Sofia Conti',
                'location': 'Milan, Italy',
                'trip_title': 'Mallorca Tramuntana Finca Retreat',
                'rating': 5,
                'quote': 'TRAVELISTA understands the rare luxury of slowness. The limestone finca, morning espresso overlooking the ridges, and candlelit dinner under ancient olive trees felt like stepping into a timeless film.',
                'travel_month': 'May 2026',
                'display_order': 6,
            },
        ]
        for t in testimonials_data:
            Testimonial.objects.update_or_create(name=t['name'], trip_title=t['trip_title'], defaults=t)

        gallery_data = [
            {
                'title': 'Golden Hour Cliff Terrace',
                'location': 'Positano, Amalfi Coast',
                'category': 'Coastal',
                'image_path': 'tours/images/hero_banner.jpg',
                'caption': 'Lantern-lit limestone overlooking emerald Tyrrhenian waters at twilight.',
                'display_order': 1,
            },
            {
                'title': 'Dawn Over the Koi Pond',
                'location': 'Higashiyama, Kyoto',
                'category': 'Culture',
                'image_path': 'tours/images/dest_kyoto.jpg',
                'caption': 'Before-hours stillness framed by moss gardens, bamboo, and warm morning mist.',
                'display_order': 2,
            },
            {
                'title': 'Caldera Infinity Retreat',
                'location': 'Oia, Santorini',
                'category': 'Coastal',
                'image_path': 'tours/images/dest_santorini.jpg',
                'caption': 'Whitewashed curves meeting amber horizon light above the Aegean Sea.',
                'display_order': 3,
            },
            {
                'title': 'Emerald Canopy Sanctuary',
                'location': 'Ubud, Bali',
                'category': 'Sanctuaries',
                'image_path': 'tours/images/dest_bali.jpg',
                'caption': 'Sunrise drifting across sculpted rice terraces from a dark-stone infinity pool.',
                'display_order': 4,
            },
            {
                'title': 'First Light on the Towers',
                'location': 'Torres del Paine, Patagonia',
                'category': 'Mountains',
                'image_path': 'tours/images/dest_patagonia.jpg',
                'caption': 'Glacial emerald waters mirroring golden granite spires at the edge of the world.',
                'display_order': 5,
            },
            {
                'title': 'Espresso & Coastal Ridges',
                'location': 'Deià, Mallorca',
                'category': 'Sanctuaries',
                'image_path': 'tours/images/about_story.jpg',
                'caption': 'Slow morning rituals on a sunlit Travertine terrace above the Tramuntana valley.',
                'display_order': 6,
            },
        ]
        for g in gallery_data:
            GalleryItem.objects.update_or_create(title=g['title'], defaults=g)

        faqs_data = [
            (1, 'Booking & Planning', 'How do I reserve a TRAVELISTA tour package and confirm my seats?',
             'Simply choose your preferred journey, open its Package Details page, select your travel date and guest count, apply any active promo code, and click Book Now. Your reservation is immediately recorded in our system and your seats are reserved right away with an instant booking reference.'),
            (2, 'Booking & Planning', 'Do I need an account to browse or book a journey?',
             'You can freely browse all destinations, itineraries, and pricing without signing in. Creating a free TRAVELISTA account lets you track all reservations, view booking references, and manage or cancel bookings anytime from your personal Dashboard.'),
            (3, 'Inclusions & Customization', 'Are flights and travel insurance included in the package prices?',
             'International airfare and personal travel insurance are excluded so you retain full flexibility over departure hubs and cabin preferences. Every package clearly lists all inclusions and exclusions—including private transfers, boutique stays, guided experiences, and curated dining.'),
            (4, 'Inclusions & Customization', 'Can itineraries be tailored for honeymoons, anniversaries, or private groups?',
             'Yes. Every signature journey can be elevated with private yachts, suite upgrades, dietary customizations, celebratory dinners, or extended nights. Mention your preferences in the Special Requests box when booking or message our concierge via the Contact form.'),
            (5, 'Offers & Pricing', 'How do promo codes and seasonal discounts work together?',
             'Many featured packages already display seasonal percentage savings. You can stack eligible active promo codes (such as GOLD10) directly inside the booking panel on each package page to preview your updated total before confirming.'),
            (6, 'Cancellations & Flexibility', 'What happens if I need to cancel or change my travel dates?',
             'Logged-in travelers can cancel directly from their Dashboard, which immediately releases reserved seats back into availability. For date shifts or bespoke travel credit options, our 24/7 concierge team is happy to assist at no stress.'),
            (7, 'On the Ground', 'What level of support is provided while I am travelling?',
             'Every TRAVELISTA journey includes private airport meet-and-greet service, hand-picked local hosts, vetted drivers, and round-the-clock concierge assistance from takeoff until your return home.'),
        ]
        for order, category, question, answer in faqs_data:
            FAQ.objects.update_or_create(
                question=question,
                defaults={'category': category, 'answer': answer, 'order': order, 'is_active': True},
            )

        self.stdout.write(self.style.SUCCESS(
            f'TRAVELISTA seeded successfully: '
            f'{Destination.objects.count()} destinations, '
            f'{TourPackage.objects.count()} packages, '
            f'{ItineraryDay.objects.count()} itinerary days, '
            f'{SpecialOffer.objects.count()} offers, '
            f'{Testimonial.objects.count()} testimonials, '
            f'{GalleryItem.objects.count()} gallery items, '
            f'{FAQ.objects.count()} FAQs.'
        ))
