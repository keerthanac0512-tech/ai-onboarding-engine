import pandas as pd

def generate_summary(file_path):
    """
    Reads CSV and prints user-wise skill summary
    """
    data = pd.read_csv(file_path)
    
    for idx, row in data.iterrows():
        print(f"User: {row['name']}")
        print(f"Skills: {row['skills']}")
        print(f"Skill Gaps: {row['skill_gaps']}")
        print(f"Recommended Roadmap: {row['roadmap']}")
        print("-"*50)