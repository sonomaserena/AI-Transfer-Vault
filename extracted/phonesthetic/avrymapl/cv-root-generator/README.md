# Sound Symbolism Motivated Root Generator

This is a tool for generating CV syllable roots designed for the constructed language *kawaba* based on cross-linguistic sound correspondence patterns. It analyses phonetic transcriptions from hundreds of languages to identify statistically significant sound-meaning correlations, then uses optimal assignment algorithms to generate phonologically-motivated roots for a CV conlang lexicon.

**Key Features:**
- Automatic extraction of concept transcriptions from the IDS database
- Analysis of transcriptions using the distinctive features of segments
- Statistical analysis of sound correspondences using chi-squared tests
- Optimal root assignment via Hungarian algorithm
- Configurable phonemic inventory, target and reserved concepts

## Quick Start

### Prerequisites

1. **Python 3.8+** with packages:
   ```bash
   pip install pandas numpy scipy panphon epitran
   ```

2. **IDS Database**: Download the [CLDF dataset from the  Intercontinental Dictionary Series](https://github.com/intercontinental-dictionary-series/ids/tree/master/cldf)

- Place `forms.csv`, `languages.csv`, and `parameters.csv` in `data/` directory

### Basic Usage

```bash
python root-generator.py
```

That's it! The script will:
1. Check for transcriptions (and extract transcriptions for all concepts if missing)
2. Analyze phonetic features across all languages
3. Calculate sound-meaning correlations
4. Generate optimal root assignments
5. Save results as a csv

### Configuration Files

Create these files in your project root:

**`phonemic-inventory.json`** - Your conlang's phoneme inventory:
```json
{
  "consonants": ["m", "pʰ", "tʰ", "kʰ", "b", "d", "ɡ", "s", "w", "l", "j"],
  "vowels": ["i", "e", "a", "o", "u"]
}
```
⚠️ Use proper IPA characters (e.g., `ɡ` not `g` for voiced velar stop)

**`target-concepts.txt`** - Concepts to generate roots for:
```
# Pronouns
2-100   # person
2-910   # I
2-920   # you
```

**`reserved-roots.txt`** - Syllables already in use:
```
# Grammatical particles
kʰa  # kind
wa   # speak
ba   # part
```

## How It Works

### 1. Data Collection

The script processes the **Intercontinental Dictionary Series (IDS)**, a comprehensive database containing translations across 319 languages for 1,310 concepts. Each concept has phonetic transcriptions from diverse language families worldwide.

### 2. Feature Extraction

Using the **panphon** library, the script extracts distinctive phonetic features from IPA transcriptions:
- Place: labial, coronal, dorsal
- Manner: nasal, stop, fricative, lateral
- Voice: voiced, voiceless
- Vowel features: height, backness, roundness

### 3. Statistical Analysis

For each concept, the script:
1. Counts feature occurrences across all languages
2. Compares to global baseline frequencies
3. Calculates chi-squared statistics
4. Identifies over/under-represented features

### 4. Optimal Assignment

Uses the **Hungarian algorithm** (Kuhn-Munkres) to find globally optimal concept → root mappings:
- Creates cost matrix: concepts × possible CV syllables
- Each cell = feature match quality score
- Algorithm minimizes total cost (maximizes overall match quality)
- Guarantees best possible assignment (not greedy)

### 5. Root Generation

For each concept:
- Extract target phonetic features from correlations
- Score all consonant-vowel combinations
- Assign best unused match
- Output root with quality metrics

## Output Files

### `output/generated_roots.csv`
Your generated roots with metadata:
```csv
concept_id,concept_name,root,consonant,vowel,correlation_score,match_score
```

**Columns:**
- `correlation_score`: Statistical significance of concept's feature patterns
- `match_score`: How well the assigned root matches target features (higher = better)

### `output/correlations/{concept_id}_correlations.csv`
Detailed feature analysis per concept:
```csv
feature,score,observed,expected,ratio
```

### `output/global_features.csv`
Baseline feature frequencies across all languages

### `output/concept_correlation_summary.csv`
Overview of correlation strength for all concepts

## Data Attribution

### Intercontinental Dictionary Series (IDS)

This tool uses data from the **Intercontinental Dictionary Series (IDS)**, a collaborative project providing standardized vocabulary lists across diverse languages.

**Citation:**
```
Key, Mary Ritchie & Comrie, Bernard (eds.) 2015-2024. 
The Intercontinental Dictionary Series. 
Leipzig: Max Planck Institute for Evolutionary Anthropology. 
Available at: http://ids.clld.org/
```

**Data Details:**
- 319 languages from diverse families and geographic regions
- 1,310 standardized concepts (Swadesh-style lists + extensions)
- ~437,902 word forms with phonetic transcriptions
- Curated by linguistic experts worldwide

**License:** Individual dictionaries may have different licenses - check the IDS website for specific terms.

## License

This tool itself is provided as-is for educational and creative purposes. 

**Important:** The IDS database has its own licensing terms - check the [IDS website](http://ids.clld.org/) for current license information before using the data in published work.