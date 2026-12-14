"""
Extract phonemic/phonetic transcriptions in IPA format from IDS data.
"""

import pandas as pd
import os

# Try to import epitran for better Cyrillic conversion
try:
    import epitran
    EPITRAN_AVAILABLE = True
except ImportError:
    EPITRAN_AVAILABLE = False
    print("⚠ Warning: epitran not installed. Cyrillic conversion will use basic mapping.")
    print("  Install with: pip install epitran")

DATA_DIR = 'data'
TRANSCRIPTIONS_DIR = 'transcriptions'


def cyrillic_to_ipa_basic(cyrillic_string):
    """
    Basic Cyrillic to IPA conversion (fallback when epitran unavailable).
    This is a simplified version for transcription systems that use Cyrillic.
    """
    cyrillic_ipa_map = {
        'а': 'a', 'б': 'b', 'в': 'v', 'г': 'ɡ', 'д': 'd', 'е': 'e',
        'ё': 'jo', 'ж': 'ʒ', 'з': 'z', 'и': 'i', 'й': 'j', 'к': 'k',
        'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r',
        'с': 's', 'т': 't', 'у': 'u', 'ф': 'f', 'х': 'x', 'ц': 'ts',
        'ч': 'tʃ', 'ш': 'ʃ', 'щ': 'ʃtʃ', 'ъ': '', 'ы': 'ɨ', 'ь': 'ʲ',
        'э': 'e', 'ю': 'ju', 'я': 'ja',
    }
    
    result = []
    for char in cyrillic_string.lower():
        result.append(cyrillic_ipa_map.get(char, char))
    return ''.join(result)


def cyrillic_to_ipa_epitran(cyrillic_string):
    """
    Convert Cyrillic to IPA using epitran (more accurate, language-aware).
    Falls back to basic conversion if epitran fails.
    """
    if not EPITRAN_AVAILABLE:
        return cyrillic_to_ipa_basic(cyrillic_string)
    
    try:
        # Try Russian transliteration (most common Cyrillic in IDS)
        epi = epitran.Epitran('rus-Cyrl')
        ipa = epi.transliterate(cyrillic_string)
        
        # If successful and not empty, return result
        if ipa and ipa.strip():
            return ipa
    except:
        pass
    
    # Fall back to basic conversion
    return cyrillic_to_ipa_basic(cyrillic_string)


def extract_transcriptions_for_concept(concept_id, data_dir=DATA_DIR, verbose=True):
    """
    Extract all IPA transcriptions for a given concept ID.
    
    Returns a pandas DataFrame with columns:
    - Language_Name
    - Form (original orthography)
    - IPA (phonetic transcription)
    """
    
    if verbose:
        print(f"Loading data for concept: {concept_id}")
        print("=" * 80)
    
    # Load the data files
    forms = pd.read_csv(f'{data_dir}/forms.csv', encoding='utf-8', low_memory=False)
    languages = pd.read_csv(f'{data_dir}/languages.csv', encoding='utf-8')
    parameters = pd.read_csv(f'{data_dir}/parameters.csv', encoding='utf-8')
    
    # Get concept name
    concept_info = parameters[parameters['ID'] == concept_id]
    if len(concept_info) == 0:
        if verbose:
            print(f"ERROR: Concept ID '{concept_id}' not found!")
        return None
    
    concept_name = concept_info.iloc[0]['Name']
    if verbose:
        print(f"Concept: {concept_name}")
        print(f"Concepticon: {concept_info.iloc[0]['Concepticon_Gloss']}")
        print()
    
    # Filter forms for this concept
    concept_forms = forms[forms['Parameter_ID'] == concept_id].copy()
    
    if len(concept_forms) == 0:
        if verbose:
            print(f"No translations found for concept {concept_id}")
        return None
    
    if verbose:
        print(f"Found {len(concept_forms)} word forms across {concept_forms['Language_ID'].nunique()} languages")
        print()
    
    # Merge with language information
    result = concept_forms.merge(
        languages[['ID', 'Name']], 
        left_on='Language_ID', 
        right_on='ID',
        suffixes=('', '_lang')
    )
    
    # Extract IPA transcriptions
    result['IPA'] = ''
    
    for idx, row in result.iterrows():
        ipa_trans = ''
        
        # Check AlternativeValues column (often contains phonemic transcription)
        if pd.notna(row.get('AlternativeValues', '')):
            ipa_trans = str(row['AlternativeValues']).strip()
        
        # If not found, check Segments column
        elif pd.notna(row.get('Segments', '')):
            ipa_trans = str(row['Segments']).strip()
        
        # If still not found, use Form as fallback
        if not ipa_trans and pd.notna(row.get('Form', '')):
            form = str(row['Form']).strip()
            # Try to detect if it's already in IPA-like format
            if any(c in form for c in 'ʃʒθðŋəɛɔɪʊæ'):
                ipa_trans = form
            else:
                # If it looks like Cyrillic, attempt conversion
                if any(c in form for c in 'абвгдежзийклмнопрстуфхцчшщъыьэюя'):
                    ipa_trans = cyrillic_to_ipa_epitran(form)
                else:
                    ipa_trans = form
        
        result.at[idx, 'IPA'] = ipa_trans
    
    # Select and order columns for output
    result_df = result[['Name', 'Form', 'IPA']].copy()
    result_df.columns = ['Language_Name', 'Form', 'IPA']
    
    # Filter out entries with no transcription
    result_df = result_df[result_df['IPA'].str.len() > 0]
    
    if verbose:
        print(f"Successfully extracted {len(result_df)} transcriptions")
        print()
        
        # Show sample
        print("Sample transcriptions (first 15):")
        print("-" * 100)
        for _, row in result_df.head(15).iterrows():
            print(f"{row['Language_Name'][:30]:30s} | {row['Form'][:25]:25s} | {row['IPA'][:35]:35s}")
    
    return result_df


if __name__ == '__main__':
    print("=" * 80)
    print("IDS Transcription Extractor")
    print("=" * 80)
    print()
    
    # Load parameters to get all concept IDs
    print("Loading concept list...")
    parameters = pd.read_csv(f'{DATA_DIR}/parameters.csv', encoding='utf-8')
    all_concepts = parameters['ID'].tolist()
    
    print(f"Found {len(all_concepts)} concepts to extract")
    print()
    
    # Create Transcriptions directory if it doesn't exist
    os.makedirs(TRANSCRIPTIONS_DIR, exist_ok=True)
    
    # Track progress
    successful = 0
    failed = 0
    skipped = 0
    
    # Extract transcriptions for each concept
    for i, concept_id in enumerate(all_concepts, 1):
        # Get concept name for display
        concept_info = parameters[parameters['ID'] == concept_id]
        concept_name = concept_info.iloc[0]['Name'] if len(concept_info) > 0 else concept_id
        
        # Show compact progress
        print(f"[{i}/{len(all_concepts)}] {concept_id:15s} ({concept_name[:40]:40s})", end=' ... ')
        
        try:
            result = extract_transcriptions_for_concept(concept_id, verbose=False)
            
            if result is not None and len(result) > 0:
                # Use the concept ID as filename
                safe_id = concept_id.replace('/', '-')
                output_file = os.path.join(TRANSCRIPTIONS_DIR, f'{safe_id}.csv')
                
                result.to_csv(output_file, index=False, encoding='utf-8')
                print(f"✓ {len(result)} transcriptions")
                successful += 1
            else:
                print(f"⊘ No data")
                skipped += 1
                
        except Exception as e:
            print(f"✗ Error: {e}")
            failed += 1
    
    # Print summary
    print("\n" + "=" * 80)
    print("EXTRACTION COMPLETE")
    print("=" * 80)
    print(f"Successful: {successful}")
    print(f"Skipped (no data): {skipped}")
    print(f"Failed: {failed}")
    print(f"Total: {len(all_concepts)}")
    print()
    print(f"Files saved to: {TRANSCRIPTIONS_DIR}")