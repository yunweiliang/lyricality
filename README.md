# sonnet-lyricality

Computes simple sound/style features (alliteration, end-sound match, syllables, etc.)
for Shakespeare's sonnets, then clusters and plots them.

## Setup
    pip install -r requirements.txt
Put the Project Gutenberg text of the sonnets at `data/raw/sonnets.txt`.

## Run
    python -m src.analyze
    pytest
