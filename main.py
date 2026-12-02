"""One Pack, One Seriously Upgraded Bowl: recipe entry."""

TEXT = """Miso-butter instant noodles (1 pack)
Broth: 400ml water, half the seasoning packet, 1 tsp miso, 1 tsp soy sauce, 1/2 tsp sugar, 1 grated garlic clove, 1 tsp sesame oil, 10g butter.
Add-ins: 1 egg, 60g frozen peas or sweetcorn, 40g baby spinach, 2 spring onions sliced, 50g cooked chicken, ham or tofu, chilli oil and sesame seeds to finish.
Method: 1) Boil water on high, add noodles and peas, cook 2 minutes. 2) Lower to a simmer, stir in miso, soy, sugar and seasoning; add protein and spinach for 1 minute. 3) Crack in the egg, cover, cook 90 seconds on low until just set. 4) Off heat, swirl in butter and sesame oil; top with spring onion, chilli oil and seeds.
Variations: swap miso for 1 tbsp peanut butter plus lime juice; or add 1 tsp curry powder and coconut milk instead of butter.
Tips: (1) less water keeps the broth rich, not diluted; (2) greens go in last so they stay bright; (3) serve immediately, before the noodles swell and go soggy."""


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
