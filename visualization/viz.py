import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_skill_distribution(file_path):
    """
    Reads a CSV file with columns: 'name', 'skills', 'skill_gaps', 'roadmap'
    Plots distribution of all skills across users
    """
    data = pd.read_csv(file_path)

    # Convert skills column to list of individual skills
    all_skills = []
    for skills in data['skills']:
        if pd.notna(skills):
            all_skills.extend([s.strip() for s in skills.split(',')])

    plt.figure(figsize=(10,6))
    sns.countplot(x=all_skills, order=pd.Series(all_skills).value_counts().index)
    plt.xticks(rotation=45)
    plt.title("Skill Distribution Across Users")
    plt.tight_layout()
    plt.show()