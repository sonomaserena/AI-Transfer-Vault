"""
Generates CV syllable roots based on cross-linguistic phonetic correlations:
1. Extracts distinctive features from all transcription files
2. Calculates feature frequencies per concept
3. Compares to global baseline to find significant correlations
4. Maps highest-scoring features to phonemic inventory
5. Generates unique CV roots avoiding duplicates
"""

import pandas as pd
import numpy as np
import glob
import os
import json
from collections import defaultdict, Counter
from scipy.optimize import linear_sum_assignment
import panphon

# Configuration
DATA_DIR = 'data'
TRANSCRIPTIONS_DIR = 'transcriptions'
OUTPUT_DIR = 'output'
INVENTORY_FILE = 'phonemic-inventory.json'
TARGET_CONCEPTS_FILE = 'target-concepts.txt'
RESERVED_ROOTS_FILE = 'reserved-roots.txt'

# Initialize panphon
ft = panphon.FeatureTable()

class FeatureExtractor:
    """Extract distinctive features from IPA transcriptions."""
    
    def __init__(self):
        self.ft = panphon.FeatureTable()
    
    def extract_segments(self, ipa_string):
        """Extract individual segments from IPA transcription."""
        if pd.isna(ipa_string) or not ipa_string:
            return []
        
        ipa = str(ipa_string).strip()
        
        # Split into segments (basic splitting)
        segments = []
        i = 0
        while i < len(ipa):
            segment = ipa[i]
            
            # Try adding diacritics
            j = i + 1
            while j < len(ipa) and ipa[j] in 'ːʰʷʲˠˤʼ̥̩̯̰̤̪̺̃̚':
                segment += ipa[j]
                j += 1
            
            segments.append(segment)
            i = j if j > i + 1 else i + 1
        
        return segments
    
    def get_features(self, segment):
        """Get distinctive features for a segment using panphon."""
        try:
            vec = self.ft.fts(segment)
            if vec:
                return vec
        except:
            pass
        return None
    
    def extract_features_from_word(self, ipa_word):
        """Extract all features from a word."""
        segments = self.extract_segments(ipa_word)
        features_list = []
        
        for seg in segments:
            feats = self.get_features(seg)
            if feats:
                features_list.append((seg, feats))
        
        return features_list


class CorrelationAnalyzer:
    """Analyze feature-concept correlations."""
    
    def __init__(self):
        self.extractor = FeatureExtractor()
        self.global_features = Counter()  # Global feature counts
        self.concept_features = {}  # Per-concept feature counts
        self.total_segments = 0
        self.concept_segments = {}
        
    def process_all_transcripts(self):
        """Process all transcript files to build global baseline."""
        print("Processing all transcripts for global baseline...")
        
        csv_files = glob.glob(os.path.join(TRANSCRIPTIONS_DIR, '*.csv'))
        print(f"Found {len(csv_files)} transcript files")
        
        for i, csv_file in enumerate(csv_files, 1):
            concept_id = os.path.basename(csv_file).replace('.csv', '')
            
            if i % 100 == 0:
                print(f"  Processed {i}/{len(csv_files)} files...")
            
            try:
                df = pd.read_csv(csv_file, encoding='utf-8')
                
                # Initialize concept counter
                concept_counter = Counter()
                concept_seg_count = 0
                
                # Process each transcription
                for _, row in df.iterrows():
                    if pd.notna(row.get('IPA', '')):
                        features = self.extractor.extract_features_from_word(row['IPA'])
                        
                        for seg, feat_vec in features:
                            # Count features
                            for feat_name, feat_value in feat_vec.items():
                                if feat_value != 0:  # Only count specified features
                                    feature_key = f"{feat_name}={'+' if feat_value > 0 else '-'}"
                                    self.global_features[feature_key] += 1
                                    concept_counter[feature_key] += 1
                            
                            self.total_segments += 1
                            concept_seg_count += 1
                
                # Store concept-specific data
                self.concept_features[concept_id] = concept_counter
                self.concept_segments[concept_id] = concept_seg_count
                
            except Exception as e:
                print(f"  Error processing {concept_id}: {e}")
        
        print(f"✓ Processed {len(csv_files)} concepts")
        print(f"✓ Total segments: {self.total_segments}")
        print(f"✓ Unique features: {len(self.global_features)}")
        print()
    
    def calculate_correlation_scores(self):
        """Calculate correlation scores for each concept."""
        print("Calculating correlation scores...")
        
        scores = {}
        
        for concept_id, concept_counter in self.concept_features.items():
            if self.concept_segments[concept_id] == 0:
                continue
            
            concept_scores = {}
            
            for feature, concept_count in concept_counter.items():
                global_count = self.global_features[feature]
                
                # Calculate expected frequency
                concept_total = self.concept_segments[concept_id]
                global_total = self.total_segments
                expected = (global_count / global_total) * concept_total
                
                # Calculate observed frequency
                observed = concept_count
                
                # Calculate chi-squared component for this feature
                if expected > 0:
                    chi_sq = ((observed - expected) ** 2) / expected
                    
                    # Calculate direction (over/under-represented)
                    direction = 1 if observed > expected else -1
                    
                    # Score combines significance and direction
                    score = direction * chi_sq
                    concept_scores[feature] = {
                        'score': score,
                        'observed': observed,
                        'expected': expected,
                        'ratio': observed / expected if expected > 0 else 0
                    }
            
            # Sort by absolute score (significance)
            sorted_scores = sorted(
                concept_scores.items(),
                key=lambda x: abs(x[1]['score']),
                reverse=True
            )
            
            scores[concept_id] = sorted_scores
        
        print(f"✓ Calculated scores for {len(scores)} concepts")
        print()
        return scores
    
    def save_results(self, scores, output_dir):
        """Save analysis results to files."""
        os.makedirs(output_dir, exist_ok=True)
        
        # Save global feature frequencies
        global_df = pd.DataFrame([
            {'feature': feat, 'count': count, 'frequency': count / self.total_segments}
            for feat, count in self.global_features.most_common()
        ])
        global_df.to_csv(os.path.join(output_dir, 'global_features.csv'), index=False)
        print(f"✓ Saved global features to: {os.path.join(output_dir, 'global_features.csv')}")
        
        # Save per-concept correlation scores
        for concept_id, concept_scores in scores.items():
            df = pd.DataFrame([
                {
                    'feature': feat,
                    'score': data['score'],
                    'observed': data['observed'],
                    'expected': data['expected'],
                    'ratio': data['ratio']
                }
                for feat, data in concept_scores[:50]  # Top 50 features
            ])
            
            concept_file = os.path.join(output_dir, 'correlations', f'{concept_id}_correlations.csv')
            os.makedirs(os.path.dirname(concept_file), exist_ok=True)
            df.to_csv(concept_file, index=False)
        
        print(f"✓ Saved correlation scores for {len(scores)} concepts")
        print()

class RootGenerator:
    """Generate CV syllable roots from phonemic inventory based on feature correlations."""
    
    def __init__(self, inventory_file, correlation_scores, reserved_roots=None, concept_names=None):
        self.inventory = self.load_inventory(inventory_file)
        self.correlation_scores = correlation_scores
        self.used_syllables = set(reserved_roots) if reserved_roots else set()
        self.concept_names = concept_names if concept_names else {}
        self.ft = panphon.FeatureTable()
        
    def load_inventory(self, inventory_file):
        """Load phonemic inventory from JSON file."""
        with open(inventory_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def get_segment_features(self, segment):
        """Get feature vector for a segment."""
        try:
            return self.ft.fts(segment)
        except:
            return None
    
    def calculate_segment_match_score(self, segment, target_features):
        """Calculate how well a segment matches target features."""
        seg_features = self.get_segment_features(segment)
        if not seg_features:
            return 0
        
        # If no target features, return small positive score (allows any segment)
        if not target_features:
            return 0.1
        
        score = 0
        for feat, target_value in target_features.items():
            seg_value = seg_features.get(feat, 0)
            # Award points for matching feature sign (positive/negative)
            # Compare sign rather than exact weighted value
            if seg_value != 0 and target_value != 0:
                if (seg_value > 0 and target_value > 0) or (seg_value < 0 and target_value < 0):
                    score += abs(target_value)  # Weight by importance
        
        return score
    
    def extract_target_features(self, concept_scores, phone_type):
        """Extract target features for consonants or vowels."""
        target_features = {}
        
        # Filter scores by phone type
        for feature, data in concept_scores[:20]:  # Top 20 features
            feat_name, feat_value = feature.split('=')
            value = 1 if feat_value == '+' else -1
            
            # Consonant features
            if phone_type == 'consonant':
                if feat_name in ['cons', 'son', 'cont', 'delrel', 'lat', 'nas', 'strid', 
                                'voi', 'lab', 'cor', 'ant', 'distr', 'dor', 'hi', 'lo', 
                                'back', 'front', 'tense', 'round']:
                    # Weight by score
                    target_features[feat_name] = value * abs(data['score'])
            
            # Vowel features  
            elif phone_type == 'vowel':
                if feat_name in ['syl', 'son', 'cont', 'hi', 'lo', 'back', 'front', 
                                'tense', 'round', 'long', 'voi']:
                    target_features[feat_name] = value * abs(data['score'])
        
        return target_features
    
    def find_best_match(self, inventory_segments, target_features):
        """Find best matching segment from inventory."""
        best_segment = None
        best_score = -float('inf')
        
        for segment in inventory_segments:
            score = self.calculate_segment_match_score(segment, target_features)
            if score > best_score:
                best_score = score
                best_segment = segment
        
        return best_segment
    
    def generate_roots(self):
        """Generate CV roots for all concepts using Hungarian algorithm for optimal assignment."""
        print("Generating roots with optimal assignment...")
        
        # Get all concepts sorted by correlation strength
        concept_ranking = []
        for concept_id, concept_scores in self.correlation_scores.items():
            if concept_scores:
                avg_score = np.mean([abs(s[1]['score']) for s in concept_scores[:10]])
                concept_ranking.append((concept_id, avg_score, concept_scores))
        
        concept_ranking.sort(key=lambda x: x[1], reverse=True)
        
        # Get inventory
        consonants = list(self.inventory.get('consonants', []))
        vowels = list(self.inventory.get('vowels', []))
        
        if not consonants or not vowels:
            print("  Error: Empty inventory!")
            return {}
        
        # Generate all possible CV syllables
        all_syllables = []
        for c in consonants:
            for v in vowels:
                syllable = c + v
                if syllable not in self.used_syllables:  # Exclude reserved roots
                    all_syllables.append((c, v, syllable))
        
        print(f"  Available syllables: {len(all_syllables)}")
        print(f"  Concepts to assign: {len(concept_ranking)}")
        
        if len(concept_ranking) > len(all_syllables):
            print(f"  Warning: More concepts ({len(concept_ranking)}) than available syllables ({len(all_syllables)})")
            print(f"  Will assign best {len(all_syllables)} concepts")
            concept_ranking = concept_ranking[:len(all_syllables)]
        
        # Build cost matrix (concepts × syllables)
        # Cost = negative score (hungarian minimizes, we want to maximize)
        n_concepts = len(concept_ranking)
        n_syllables = len(all_syllables)
        cost_matrix = np.zeros((n_concepts, n_syllables))
        
        print("  Building cost matrix...")
        for i, (concept_id, avg_score, concept_scores) in enumerate(concept_ranking):
            # Extract target features
            c_features = self.extract_target_features(concept_scores, 'consonant')
            v_features = self.extract_target_features(concept_scores, 'vowel')
            
            for j, (c, v, syllable) in enumerate(all_syllables):
                # Calculate match score for this concept-syllable pair
                c_score = self.calculate_segment_match_score(c, c_features)
                v_score = self.calculate_segment_match_score(v, v_features)
                total_score = (c_score + v_score) / 2
                
                # Cost is negative score (to convert maximization to minimization)
                cost_matrix[i, j] = -total_score
        
        # Apply Hungarian algorithm
        print("  Running Hungarian algorithm...")
        row_indices, col_indices = linear_sum_assignment(cost_matrix)
        
        # Build results
        roots = {}
        for i, j in zip(row_indices, col_indices):
            concept_id, avg_score, concept_scores = concept_ranking[i]
            c, v, syllable = all_syllables[j]
            match_score = -cost_matrix[i, j]  # Convert back to positive
            
            roots[concept_id] = {
                'root': syllable,
                'consonant': c,
                'vowel': v,
                'correlation_score': avg_score,
                'match_score': match_score,
                'concept_name': self.concept_names.get(concept_id, '')
            }
            
            self.used_syllables.add(syllable)
        
        print(f"✓ Generated {len(roots)} optimal roots")
        print()
        return roots
    
    def save_roots(self, roots, output_dir):
        """Save generated roots to file."""
        df = pd.DataFrame([
            {
                'concept_id': cid,
                'concept_name': data.get('concept_name', ''),
                'root': data['root'],
                'consonant': data['consonant'],
                'vowel': data['vowel'],
                'correlation_score': data['correlation_score'],
                'match_score': data.get('match_score', 0)
            }
            for cid, data in roots.items()
        ]).sort_values('correlation_score', ascending=False)
        
        output_file = os.path.join(output_dir, 'generated_roots.csv')
        df.to_csv(output_file, index=False, encoding='utf-8')
        print(f"✓ Saved roots to: {output_file}")
        
        # Also save as JSON for easier programmatic access
        json_file = os.path.join(output_dir, 'generated_roots.json')
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(roots, f, indent=2, ensure_ascii=False)
        print(f"✓ Saved roots to: {json_file}")


def load_target_concepts(filepath):
    """Load target concepts from file (one concept ID per line, # for comments)."""
    if not os.path.exists(filepath):
        return None
    
    concepts = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            # Skip empty lines and comments
            if line and not line.startswith('#'):
                # Extract just the concept ID (before any comment)
                concept_id = line.split('#')[0].strip()
                if concept_id:
                    concepts.append(concept_id)
    
    return concepts if concepts else None


def load_reserved_roots(filepath):
    """Load reserved roots from file (one root per line, # for comments)."""
    if not os.path.exists(filepath):
        return set()
    
    reserved = set()
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            # Skip empty lines and comments
            if line and not line.startswith('#'):
                # Extract just the root (before any comment)
                root = line.split('#')[0].strip()
                if root:
                    reserved.add(root)
    
    return reserved


def extract_transcriptions_if_needed():
    """Check if transcriptions exist, if not run transcription extractor."""
    # Check if transcriptions directory exists and has files
    if os.path.exists(TRANSCRIPTIONS_DIR):
        csv_files = glob.glob(os.path.join(TRANSCRIPTIONS_DIR, '*.csv'))
        if csv_files:
            print(f"✓ Found {len(csv_files)} existing transcription files")
            return True
    
    # No transcriptions found - need to extract them
    print("⚠ No transcriptions found - extracting from IDS database...")
    print()
    
    # Check if data directory exists
    if not os.path.exists(DATA_DIR):
        print(f"✗ Error: Data directory not found: {DATA_DIR}")
        return False
    
    # Check for required files
    required_files = ['forms.csv', 'languages.csv', 'parameters.csv']
    for file in required_files:
        filepath = os.path.join(DATA_DIR, file)
        if not os.path.exists(filepath):
            print(f"✗ Error: Required file not found: {filepath}")
            print("  Please ensure IDS database is complete")
            return False
    
    # Create transcriptions directory
    os.makedirs(TRANSCRIPTIONS_DIR, exist_ok=True)
    
    # Extract transcriptions for all concepts
    try:
        print("Loading IDS database...")
        forms = pd.read_csv(f'{DATA_DIR}/forms.csv', encoding='utf-8', low_memory=False)
        languages = pd.read_csv(f'{DATA_DIR}/languages.csv', encoding='utf-8')
        parameters = pd.read_csv(f'{DATA_DIR}/parameters.csv', encoding='utf-8')
        
        all_concepts = parameters['ID'].tolist()
        print(f"Extracting transcriptions for {len(all_concepts)} concepts...")
        
        successful = 0
        skipped = 0
        
        for i, concept_id in enumerate(all_concepts, 1):
            if i % 100 == 0:
                print(f"  Progress: {i}/{len(all_concepts)} concepts...")
            
            # Get concept forms
            concept_forms = forms[forms['Parameter_ID'] == concept_id].copy()
            
            if len(concept_forms) == 0:
                skipped += 1
                continue
            
            # Merge with language info
            result = concept_forms.merge(
                languages[['ID', 'Name']], 
                left_on='Language_ID', 
                right_on='ID',
                suffixes=('', '_lang')
            )
            
            # Extract IPA
            result['IPA'] = ''
            for idx, row in result.iterrows():
                ipa_trans = ''
                
                # Check AlternativeValues
                if pd.notna(row.get('AlternativeValues', '')):
                    ipa_trans = str(row['AlternativeValues']).strip()
                # Check Segments
                elif pd.notna(row.get('Segments', '')):
                    ipa_trans = str(row['Segments']).strip()
                # Use Form as fallback
                elif pd.notna(row.get('Form', '')):
                    ipa_trans = str(row['Form']).strip()
                
                result.at[idx, 'IPA'] = ipa_trans
            
            # Select columns and filter
            result_df = result[['Name', 'Form', 'IPA']].copy()
            result_df.columns = ['Language_Name', 'Form', 'IPA']
            result_df = result_df[result_df['IPA'].str.len() > 0]
            
            if len(result_df) > 0:
                # Save to file
                safe_id = concept_id.replace('/', '-')
                output_file = os.path.join(TRANSCRIPTIONS_DIR, f'{safe_id}.csv')
                result_df.to_csv(output_file, index=False, encoding='utf-8')
                successful += 1
            else:
                skipped += 1
        
        print()
        print("=" * 80)
        print("TRANSCRIPTION EXTRACTION COMPLETE")
        print("=" * 80)
        print(f"Extracted: {successful} concepts")
        print(f"Skipped (no data): {skipped}")
        print(f"Files saved to: {TRANSCRIPTIONS_DIR}")
        print()
        
        return True
        
    except Exception as e:
        print(f"✗ Error during transcription extraction: {e}")
        return False


def main():
    """Main pipeline."""
    print("=" * 80)
    print("CV ROOT GENERATOR")
    print("=" * 80)
    print()
    
    # Check for transcriptions and extract if needed
    print("Checking for transcriptions...")
    if not extract_transcriptions_if_needed():
        print("✗ Failed to extract transcriptions. Cannot continue.")
        return
    print()
    
    # Load target concepts from file
    print("Loading configuration...")
    target_concepts = load_target_concepts(TARGET_CONCEPTS_FILE)
    if target_concepts:
        print(f"✓ Loaded {len(target_concepts)} target concepts from {TARGET_CONCEPTS_FILE}")
    else:
        print(f"⚠ No target concepts file found at {TARGET_CONCEPTS_FILE}")
        print("  Will process all concepts")
    
    # Load reserved roots
    reserved_roots = load_reserved_roots(RESERVED_ROOTS_FILE)
    if reserved_roots:
        print(f"✓ Loaded {len(reserved_roots)} reserved roots from {RESERVED_ROOTS_FILE}")
        print(f"  Reserved: {', '.join(sorted(reserved_roots))}")
    else:
        print(f"  No reserved roots file found at {RESERVED_ROOTS_FILE}")
    print()
    
    # Stage 1: Feature Extraction and Correlation Analysis
    print("Stage 1: Extracting features and calculating correlations...")
    analyzer = CorrelationAnalyzer()
    analyzer.process_all_transcripts()
    scores = analyzer.calculate_correlation_scores()
    
    # Load concept names from parameters.csv
    print("\nLoading concept names...")
    concept_names = {}
    try:
        parameters = pd.read_csv(f'{DATA_DIR}/parameters.csv', encoding='utf-8')
        concept_names = dict(zip(parameters['ID'], parameters['Name']))
        print(f"✓ Loaded {len(concept_names)} concept names")
    except Exception as e:
        print(f"⚠ Warning: Could not load concept names: {e}")
        print("  Continuing without concept names in output")
    
    # Filter to target concepts if specified
    if target_concepts is not None:
        print(f"\nFiltering to {len(target_concepts)} target concepts...")
        filtered_scores = {k: v for k, v in scores.items() if k in target_concepts}
        
        # Report any missing concepts
        missing = set(target_concepts) - set(filtered_scores.keys())
        if missing:
            print(f"⚠ Warning: {len(missing)} target concepts not found in data:")
            for concept_id in sorted(missing)[:10]:  # Show first 10
                concept_name = concept_names.get(concept_id, 'unknown')
                print(f"  - {concept_id} ({concept_name})")
            if len(missing) > 10:
                print(f"  ... and {len(missing) - 10} more")
        
        print(f"✓ Successfully filtered to {len(filtered_scores)} concepts")
        scores = filtered_scores
    else:
        print(f"Processing all {len(scores)} concepts...")
    
    analyzer.save_results(scores, OUTPUT_DIR)
    print()
    
    # Stage 2: Root Generation
    print("Stage 2: Generating CV roots...")
    if os.path.exists(INVENTORY_FILE):
        generator = RootGenerator(INVENTORY_FILE, scores, reserved_roots, concept_names)
        roots = generator.generate_roots()
        generator.save_roots(roots, OUTPUT_DIR)
    else:
        print(f"⚠ Inventory file not found: {INVENTORY_FILE}")

if __name__ == '__main__':
    main()