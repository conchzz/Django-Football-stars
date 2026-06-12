from django.core.management.base import BaseCommand

from players.models import Club, Player, PlayerProfile, Position


class Command(BaseCommand):
    help = "Create sample football players."

    def handle(self, *args, **options):
        forward, _ = Position.objects.get_or_create(name="Forward", short_name="FW")
        winger, _ = Position.objects.get_or_create(name="Winger", short_name="WG")
        striker, _ = Position.objects.get_or_create(name="Striker", short_name="ST")
        midfielder, _ = Position.objects.get_or_create(name="Midfielder", short_name="MF")

        inter_miami, _ = Club.objects.get_or_create(
            name="Inter Miami",
            defaults={"country": "USA", "city": "Miami", "founded_year": 2018},
        )
        al_nassr, _ = Club.objects.get_or_create(
            name="Al Nassr",
            defaults={"country": "Saudi Arabia", "city": "Riyadh", "founded_year": 1955},
        )
        real_madrid, _ = Club.objects.get_or_create(
            name="Real Madrid",
            defaults={"country": "Spain", "city": "Madrid", "founded_year": 1902},
        )
        man_city, _ = Club.objects.get_or_create(
            name="Manchester City",
            defaults={"country": "England", "city": "Manchester", "founded_year": 1880},
        )

        samples = [
            ("Lionel Messi", "Argentina", "1987-06-24", 10, "30.00", "left", inter_miami, [forward, winger], "/static/images/players/messi.png", 170, 72, "2004-10-16", "Lionel Messi is known for dribbling, passing, creativity, and goal scoring."),
            ("Cristiano Ronaldo", "Portugal", "1985-02-05", 7, "15.00", "right", al_nassr, [forward, striker], "/static/images/players/ronaldo.png", 187, 83, "2002-08-14", "Cristiano Ronaldo is famous for finishing, athleticism, and scoring records."),
            ("Kylian Mbappe", "France", "1998-12-20", 9, "180.00", "right", real_madrid, [forward, winger], "/static/images/players/mbappe.png", 178, 75, "2015-12-02", "Kylian Mbappe is known for speed, direct attacking, and World Cup performances."),
            ("Erling Haaland", "Norway", "2000-07-21", 9, "180.00", "left", man_city, [striker], "/static/images/players/haaland.png", 194, 88, "2016-05-12", "Erling Haaland is recognized for power, movement, and a high scoring rate."),
            ("Jude Bellingham", "England", "2003-06-29", 5, "180.00", "right", real_madrid, [midfielder], "/static/images/players/bellingham.png", 186, 75, "2019-08-06", "Jude Bellingham is a midfielder with strong ball carrying and pressing."),
        ]

        for name, nationality, birth_date, number, value, foot, club, positions, photo_url, height, weight, debut, bio in samples:
            player, _ = Player.objects.get_or_create(
                name=name,
                defaults={
                    "nationality": nationality,
                    "birth_date": birth_date,
                    "shirt_number": number,
                    "market_value": value,
                    "dominant_foot": foot,
                    "status": "active",
                    "is_featured": True,
                    "photo_url": photo_url,
                    "club": club,
                },
            )
            player.photo_url = photo_url
            player.save()
            player.positions.set(positions)
            PlayerProfile.objects.get_or_create(
                player=player,
                defaults={
                    "height_cm": height,
                    "weight_kg": weight,
                    "debut_date": debut,
                    "biography": bio,
                },
            )

        self.stdout.write(self.style.SUCCESS("Sample data created."))
