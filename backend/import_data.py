import pandas as pd
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from prediction.models import College, CutoffData

def map_branch(stream):
    """Map CSV stream to branch choice"""
    branch_mapping = {
        'Computer Science and Engineering': 'CSE',
        'Electrical Engineering': 'EE',
        'Mechanical Engineering': 'ME',
        'Civil Engineering': 'CE',
        'Chemical Engineering': 'CHE',
        'Electronics and Communication': 'ECE',
        'Aerospace Engineering': 'AERO',
        'Biotechnology': 'BIOTECH',
        'Mining Engineering': 'MINING',
        'Metallurgical Engineering': 'METALLURGY',
        'Earthquake Engineering': 'EARTHQUAKE',
        'Materials Science': 'MATERIALS',
        'Pharmaceutical Engineering': 'PHARMA',
        'Biomedical Engineering': 'BIOMED',
        'Information Technology': 'IT',
        'CSE': 'CSE',
        'Electrical': 'EE',
        'Mechanical': 'ME',
        'Civil': 'CE',
        'Electronics': 'ECE',
        'IT': 'IT',
        'Aerospace': 'AERO',
        'Chemical': 'CHE',
        'Biotechnology': 'BIOTECH',
        'Metallurgical': 'METALLURGY',
        'Pharmaceutical': 'PHARMA',
        'Computer Engineering': 'CSE',
        'Biomedical': 'BIOMED',
        'Mining': 'MINING',
        'Petroleum': 'CHE',  # Map to Chemical as fallback
    }
    return branch_mapping.get(stream, 'CSE')  # Default to CSE

def map_category(type_val, college_name):
    """Map CSV type to category choice"""
    if type_val == 'IIT':
        if 'Indian Institute of Technology' in college_name or 'IIT' in college_name:
            return 'IIT'
        elif 'National Institute of Technology' in college_name or 'NIT' in college_name:
            return 'NIT'
        elif 'Indian Institute of Information Technology' in college_name or 'IIIT' in college_name:
            return 'IIIT'
        else:
            return 'OTHER'
    elif type_val == 'NIT':
        return 'NIT'
    elif type_val == 'IIIT':
        return 'IIIT'
    elif type_val == 'Private':
        return 'PRIVATE'
    else:
        return 'OTHER'

def map_quota_to_category(quota):
    """Map CSV quota to category field (GEN, OBC, SC, ST, EWS, PwD)"""
    quota_mapping = {
        'General': 'GEN',
        'OBC': 'OBC',
        'SC': 'SC',
        'ST': 'ST',
        'EWS': 'EWS',
        'PwD': 'PwD',
    }
    return quota_mapping.get(quota, 'GEN')  # Default to GEN

def map_exam_type(college_name):
    """Determine exam type based on college name"""
    if 'Indian Institute of Technology' in college_name or 'IIT' in college_name:
        return 'ADVANCED'
    else:
        return 'MAINS'

def import_college_data(csv_file_path):
    """Import college data from CSV to MongoDB"""
    try:
        # Read CSV file - assume headers exist for new format
        df = pd.read_csv(csv_file_path)
        print(f"Loaded {len(df)} rows from CSV")
        print(f"Columns: {list(df.columns)}")
        print(f"First few rows:")
        print(df.head())

        colleges_created = 0
        cutoffs_created = 0

        for index, row in df.iterrows():
            try:
                # Extract college info
                college_name = row['college_name']
                location = row['location']
                category = map_category(row['type'], college_name)
                branch = map_branch(row['stream'])
                quota = row['quota']
                nirf_ranking = row['nirf_rank'] if pd.notna(row['nirf_rank']) else None

                # Create or get college
                college, created = College.objects.get_or_create(
                    name=college_name,
                    branch=branch,
                    quota=quota,
                    defaults={
                        'location': location,
                        'category': category,
                        'seat_pool': 'Gender Neutral',
                        'nirf_ranking': nirf_ranking,
                    }
                )

                if created:
                    colleges_created += 1
                    print(f"Created college: {college}")

                # Import cutoff data for each year
                years = ['2021', '2022', '2023', '2024', '2025']
                exam_type = map_exam_type(college_name)
                
                # Map quota from CSV to category
                cutoff_category = map_quota_to_category(quota)

                for year in years:
                    cutoff_col = f'cutoff_{year}'
                    if cutoff_col in row and pd.notna(row[cutoff_col]):
                        closing_rank = int(row[cutoff_col])

                        # Create cutoff data with category
                        cutoff, cutoff_created = CutoffData.objects.get_or_create(
                            college=college,
                            year=int(year),
                            exam_type=exam_type,
                            category=cutoff_category,
                            defaults={
                                'closing_rank': closing_rank,
                            }
                        )

                        if cutoff_created:
                            cutoffs_created += 1

            except Exception as e:
                print(f"Error processing row {index}: {e}")
                continue

        print(f"Import completed: {colleges_created} colleges created, {cutoffs_created} cutoffs created")

    except Exception as e:
        print(f"Import failed: {e}")
        sys.exit(1)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python import_data.py <path_to_csv_file>")
        sys.exit(1)

    csv_file = sys.argv[1]
    if not os.path.exists(csv_file):
        print(f"CSV file not found: {csv_file}")
        sys.exit(1)

    import_college_data(csv_file)
