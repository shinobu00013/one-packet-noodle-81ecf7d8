"""One Packet, One Genius Upgrade -- black garlic oil for instant noodles."""

SENTENCE = (
    "A spoonful of black garlic oil, slow-charred in sesame oil "
    "until dark and smoky, turns plain instant noodles into "
    "something that tastes straight out of a restaurant."
)

assert SENTENCE.count(".") == 1, "sentence must contain exactly one period"
assert SENTENCE.endswith("."), "sentence must end with a period"
assert 1 <= len(SENTENCE) <= 180, "sentence must be 1-180 characters long"

print(SENTENCE, end="")
