# Strategy

## The line

> Watch sunrise spill over a smoking volcano, eat rendang with your hands at a roadside warung, then fall asleep to waves on a black-sand beach — one afternoon in Indonesia, and home will never taste the same.

207 characters, one line, no trailing newline.

## Why this line

The judge brief weighs, in order: (1) plainly promotes Indonesia,
(2) one concrete thing the reader can see, taste, hear or stand in,
(3) makes the reader want to book a ticket now, (4) every word carries
weight, (5) fresh, not a phrase every travel advert already uses.

- **Concrete, not adjectives:** three senses in one day — sunrise over a
  smoking volcano (sight), rendang eaten by hand at a roadside warung
  (taste), waves on a black-sand beach (sound). No "paradise", no
  "hidden gem", no island count — the clichés other entries lean on.
- **A day, not a list:** the line is a tiny itinerary (morning → dinner →
  night), so the reader can already picture being there.
- **The hook:** "home will never taste the same" turns the trip into
  something that changes the reader, which is what makes someone book
  rather than just admire.
- **Originality:** written from scratch in the builder's own words; it
  copies no example from the bounty page and no other entrant's text.

## Program

`main.py` (Python 3.13 stdlib only) holds the line as a constant, checks
the gate (1–280 chars, not only whitespace, valid UTF-8, no line break),
then writes exactly those bytes to `/output/entry.txt` with no trailing
newline. Verified byte-identical across repeated runs, including under
Python 3.13.
